# Week 9/10: Load pickle model | Week 10/11: Gradio GUI deployment (single & batch)
import pickle
from pathlib import Path
import gradio as gr
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "best_price_model.sav"
BATCH_OUT = BASE_DIR / "outputs" / "batch_predictions.csv"
CAT_COLS = ["source", "destination", "cab_type", "name", "short_summary"]

with open(MODEL_PATH, "rb") as f:
    bundle = pickle.load(f)

model = bundle["model"]
scaler = bundle["scaler"]
features = bundle["features"]
medians = bundle["medians"]
opts = bundle["options"]


def prepare_features(df):
    """Encode and scale ride records to match training features."""
    work = df.copy()
    for col, val in medians.items():
        if col in work.columns:
            work[col] = pd.to_numeric(work[col], errors="coerce").fillna(val)
        else:
            work[col] = val
    for col in CAT_COLS:
        if col in work.columns:
            work[col] = work[col].fillna(opts[col][0])
        else:
            work[col] = opts[col][0]

    encoded = pd.get_dummies(
        work[list(medians.keys()) + CAT_COLS], columns=CAT_COLS, dtype=float
    )
    return scaler.transform(encoded.reindex(columns=features, fill_value=0.0))


def predict_single(cab_type, name, source, destination, distance, surge, hour, weather):
    """Predict price for a single ride."""
    row = pd.DataFrame([{
        "cab_type": cab_type, "name": name, "source": source,
        "destination": destination, "distance": float(distance),
        "surge_multiplier": float(surge), "hour": int(hour),
        "short_summary": weather,
    }])
    price = max(0.0, float(model.predict(prepare_features(row))[0]))
    return f"Predicted Price: ${price:.2f} (Test R2: {bundle['r2']})"


def predict_batch(csv_file):
    """Predict prices for multiple rides from an uploaded CSV."""
    if csv_file is None:
        return "Upload a CSV file.", pd.DataFrame(), None
    path = csv_file if isinstance(csv_file, (str, Path)) else csv_file.name
    df = pd.read_csv(path)
    df["predicted_price"] = np.round(np.clip(model.predict(prepare_features(df)), 0, None), 2)
    BATCH_OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(BATCH_OUT, index=False)
    summary = f"Rows: {len(df)} | Mean Price: ${df['predicted_price'].mean():.2f}"
    return summary, df.head(20), str(BATCH_OUT)


# Week 10/11: Build single-record and multiple-record Gradio interfaces
single_ui = gr.Interface(
    fn=predict_single,
    inputs=[
        gr.Dropdown(opts["cab_type"], value="Uber", label="Cab Type"),
        gr.Dropdown(opts["name"], value="UberX", label="Service"),
        gr.Dropdown(opts["source"], value=opts["source"][0], label="Source"),
        gr.Dropdown(opts["destination"], value=opts["destination"][1], label="Destination"),
        gr.Number(value=2.0, label="Distance (miles)"),
        gr.Dropdown([1.0, 1.25, 1.5, 1.75, 2.0, 2.5], value=1.0, label="Surge"),
        gr.Number(value=12, label="Hour (0-23)"),
        gr.Dropdown(opts["short_summary"], value="Overcast", label="Weather"),
    ],
    outputs=gr.Textbox(label="Prediction"),
    title="Single Ride Price Predictor",
)

batch_ui = gr.Interface(
    fn=predict_batch,
    inputs=gr.File(file_types=[".csv"], label="Upload Rideshare CSV"),
    outputs=[
        gr.Textbox(label="Summary"),
        gr.Dataframe(label="Preview"),
        gr.File(label="Download Predictions"),
    ],
    title="Multiple Records Predictor",
)

app = gr.TabbedInterface([single_ui, batch_ui], ["Single Record", "Multiple Records"])

if __name__ == "__main__":
    app.launch()
