# Case Study 2: TaxiRideShare Analysis, Modelling & Pickle Export (Weeks 1-11)
import pickle
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent
CLEAN_PATH = BASE_DIR / "outputs" / "cleaned_taxi_rideshare.csv"
CHARTS_DIR = BASE_DIR / "charts"
MODEL_PATH = BASE_DIR / "models" / "best_price_model.sav"
CAT_COLS = ["source", "destination", "cab_type", "name", "short_summary"]
DROP_COLS = [
    "id", "timestamp", "datetime", "visibility.1",
    "apparentTemperature", "temperatureHigh", "temperatureLow",
    "temperatureMin", "temperatureMax", "dewPoint",
    "precipIntensityMax", "windGust",
]


def save_plot(filename):
    """Week 6/7: Save and close the active matplotlib figure."""
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / filename, dpi=150)
    plt.close()


def clean_data():
    """Week 5-7: Load, clean missing/invalid/outlier values, and save CSV."""
    try:
        df = pd.read_csv(BASE_DIR.parent / "data" / "TaxiRideShare.csv", low_memory=False)
    except FileNotFoundError:
        print("Dataset not found.")
        raise

    print("Raw shape:", df.shape)
    print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0])

    # Week 6/7: Fix invalid tokens, drop duplicates and missing target rows
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df.loc[df["destination"] == "?", "destination"] = np.nan
    df.loc[df["short_summary"] == "na", "short_summary"] = np.nan
    df = df.drop_duplicates().dropna(subset=["price", "source", "destination", "name"]).copy()

    # Week 4 & 6/7: Drop sparse, duplicate, and multicollinear weather columns
    df = df.drop(columns=[c for c in DROP_COLS if c in df.columns])

    # Week 6/7: Fix 0.0 temperature outlier and impute remaining nulls
    df.loc[df["temperature"] <= 1.0, "temperature"] = np.nan
    for col in df.select_dtypes(include=[np.number]).columns:
        if df[col].isna().sum() > 0:
            df[col] = df[col].fillna(df[col].median())
    df["short_summary"] = df["short_summary"].fillna(df["short_summary"].mode()[0])

    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_PATH, index=False)
    df.drop(columns=["price"]).head(10).to_csv(BASE_DIR / "outputs" / "sample_batch_input.csv", index=False)
    print("Cleaned shape:", df.shape, "| Remaining NaNs:", df.isna().sum().sum())
    return df


def run_eda(df):
    """Week 3, 4 & 6/7: Print MCT/demand summaries and save EDA charts."""
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # Week 4: MCT (mean, median, mode), std, and skewness
    stats = pd.DataFrame({
        "mean": df.mean(numeric_only=True), "median": df.median(numeric_only=True),
        "mode": df.mode(numeric_only=True).iloc[0], "std": df.std(numeric_only=True),
        "skew": df.skew(numeric_only=True),
    })
    print("\nStatistical Summary:\n", stats.round(3))

    # Week 3: Derived surge column and groupby summaries
    df["is_surge"] = (df["surge_multiplier"] > 1.0).astype(int)
    service = df.groupby(["cab_type", "name"])["price"].agg(["count", "mean", "median"])
    hourly = df.groupby("hour").agg(trips=("price", "count"), surge_pct=("is_surge", "mean"))
    weather = df.groupby("short_summary")["price"].agg(["count", "mean"])
    print("\nPrice by Service:\n", service.sort_values("mean", ascending=False).round(2))
    print("\nDemand by Weather:\n", weather.sort_values("count", ascending=False).round(2))

    # Week 4: Correlation heatmap (numeric feature relationships)
    plt.figure(figsize=(10, 7))
    sns.heatmap(df.drop(columns=["is_surge"]).corr(numeric_only=True), annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Correlation Heatmap")
    save_plot("correlation_heatmap.png")

    # Week 6/7: Hourly demand & weather demand
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].plot(hourly.index, hourly["trips"], marker="o")
    ax[0].set(title="Hourly Ride Demand", xlabel="Hour", ylabel="Trips")
    ax[1].bar(weather.index, weather["count"])
    ax[1].set_title("Trips by Weather")
    ax[1].tick_params(axis="x", rotation=35)
    save_plot("demand_analysis.png")

    # Week 6/7: Mean price by service & distance scatter
    fig, ax = plt.subplots(1, 2, figsize=(13, 5))
    sns.barplot(x="mean", y="name", hue="cab_type", data=service.reset_index().sort_values("mean", ascending=False), ax=ax[0])
    ax[0].set_title("Mean Price by Service")
    sns.scatterplot(x="distance", y="price", hue="cab_type", data=df.sample(min(3000, len(df)), random_state=42), alpha=0.5, ax=ax[1])
    ax[1].set_title("Distance vs Price")
    save_plot("price_drivers.png")


def fit_lr(name, X, y, test_size=0.2, scale=False):
    """Week 8 & 10/11: Split, optionally scale, fit LinearRegression, and score."""
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=test_size, random_state=42)
    scaler = StandardScaler() if scale else None
    if scaler:
        X_tr, X_te = scaler.fit_transform(X_tr), scaler.transform(X_te)
    model = LinearRegression().fit(X_tr, y_tr)
    pred = model.predict(X_te)
    mse = mean_squared_error(y_te, pred)
    metrics = {
        "model": name, "mse": round(mse, 4), "rmse": round(float(np.sqrt(mse)), 4),
        "train_r2": round(r2_score(y_tr, model.predict(X_tr)), 4), "test_r2": round(r2_score(y_te, pred), 4),
    }
    return metrics, model, scaler, X_te, y_te, pred


def train_and_save(df):
    """Week 8 & 9-11: Compare LinearRegression models, plot results, and pickle."""
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    work = df.drop(columns=["month", "is_surge"], errors="ignore")
    y = work["price"]
    X_num = work.select_dtypes(include=[np.number]).drop(columns=["price"])
    X_full = pd.get_dummies(work.drop(columns=["price"]), columns=CAT_COLS, drop_first=True, dtype=float)

    # Week 8: Compare Simple LR vs Multiple LR (numeric, full 80/20 & 70/30)
    r1 = fit_lr("Simple LR (distance, 80/20)", work[["distance"]], y)[0]
    r2 = fit_lr("Multiple LR (numeric, 80/20)", X_num, y)[0]
    r3, best_m, best_s, X_te_s, y_te, pred_80 = fit_lr("Multiple LR (full scaled, 80/20)", X_full, y, 0.2, True)
    r4 = fit_lr("Multiple LR (full scaled, 70/30)", X_full, y, 0.3, True)[0]

    results = pd.DataFrame([r1, r2, r3, r4]).sort_values("test_r2", ascending=False)
    print("\nModel Comparison:\n", results.to_string(index=False))
    print("\nTop 10 Price Drivers:\n", pd.Series(np.abs(best_m.coef_), index=X_full.columns).sort_values(ascending=False).head(10).round(3))

    # Week 6/7 & 8: Model R2 comparison & Actual vs Predicted
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].barh(results["model"], results["test_r2"], color="teal")
    ax[0].set(title="Test R2 Comparison", xlabel="R2 Score")
    ax[1].scatter(y_te, pred_80, alpha=0.25, s=12)
    ax[1].plot([y_te.min(), y_te.max()], [y_te.min(), y_te.max()], color="red")
    ax[1].set(title="Actual vs Predicted (Multiple LR 80/20)", xlabel="Actual Price", ylabel="Predicted Price")
    save_plot("model_performance.png")

    # Week 9/10: Serialize and verify with pickle
    bundle = {
        "model": best_m, "scaler": best_s, "features": list(X_full.columns),
        "medians": {c: float(df[c].median()) for c in X_num.columns},
        "options": {c: sorted(df[c].unique().tolist()) for c in CAT_COLS}, "r2": r3["test_r2"],
    }
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(bundle, f)
    with open(MODEL_PATH, "rb") as f:
        loaded = pickle.load(f)
    print(f"Pickle check -> intercept: {loaded['model'].intercept_:.4f}, R2: {loaded['model'].score(X_te_s, y_te):.4f}")


if __name__ == "__main__":
    cleaned_df = clean_data()
    run_eda(cleaned_df)
    train_and_save(cleaned_df)
    print("Done. Run 'python project/app_gradio.py' for GUI.")
