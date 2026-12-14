# Programming for Data Science — Portfolio & Case Study 2 (Ride Share Services)

**Student:** Tran Ngoc Thu Thao (`c7740449`)  
**Module:** Programming for Data Science (PDS) — MAIDS 2026  
**Project Title:** Ride-Share Demand Analysis and Dynamic Price Prediction (`TaxiRideShare.csv`)

---

## Overview

This repository contains my weekly practical tutorial scripts (`Weeks 1–10`) and my final Case Study 2 project predicting Uber and Lyft ride prices in [project/](project/).

- **Weekly Practicals:** Python basics & PEP 8 styling, NumPy, Pandas, statistics, file I/O, data cleaning, visualization, Linear Regression, `pickle`, and Gradio.
- **Final Project Outcome:**
  - Cleaned [TaxiRideShare.csv](data/TaxiRideShare.csv) (`33,163` valid rides with `0` missing values) and explored ride demand by hour, weather, and service type.
  - Found that **ride type** (e.g., `Lux Black XL` vs `Shared`/`UberPool`), **distance**, and **surge multiplier** affect ride price the most.
  - Built and compared Linear Regression models; the **Multiple Linear Regression (80/20)** model performed best with **`R² = 0.929`**.
  - Built a **Gradio web app** ([app_gradio.py](project/app_gradio.py)) to predict prices for both a **single ride** and **multiple rides from a CSV file**.

---

## Folder Structure

```text
.
├── data                                  # datasets and tutorial data files
│   ├── AirQualityUCI.csv                 # Week 9 air quality dataset
│   ├── AirQualityUCI.xlsx                # air quality Excel dataset
│   ├── Salary_Data.csv                   # Week 8 linear regression dataset
│   ├── TaxiRideShare.csv                 # Case Study 2 ride-share dataset (36,000 rows)
│   ├── data.csv                          # Week 6/7 fitness dataset
│   ├── diabetes(1).csv                   # Week 9/10 diabetes dataset
│   ├── weight-height.csv                 # Week 8 height-weight dataset
│   └── ...                               # supporting lab text/model files
├── project                               # Case Study 2 final project folder
│   ├── charts                            # saved EDA and model evaluation plots
│   │   ├── correlation_heatmap.png       # numeric feature correlation heatmap
│   │   ├── demand_analysis.png           # ride demand by hour and weather
│   │   ├── model_performance.png         # test R2 comparison & actual vs predicted plot
│   │   └── price_drivers.png             # service tier mean prices & distance scatter
│   ├── outputs                           # Gradio batch test inputs and results
│   │   ├── batch_predictions.csv         # generated predictions for sample batch CSV
│   │   └── sample_batch_input.csv        # 10 sample ride records for batch testing
│   ├── app_gradio.py                     # Gradio GUI (single record & batch CSV modes)
│   └── main.py                           # cleaning, EDA, LinearRegression & pickle export
├── tutorial_folder                       # weekly practical lab scripts (Weeks 1-10)
│   ├── week_1_part_1.py                  # Week 1: PEP 8 code quality & styling
│   ├── week_1_part_2.py                  # Week 1: Iris dataset inspection
│   ├── week_2_part_1.py                  # Week 2: NumPy arrays, slicing & masking
│   ├── week_2_part_2.py                  # Week 2: NumPy student scores analysis
│   ├── self_practice_week_2.py           # Week 2: extra NumPy & Pandas practice
│   ├── week_3_part_1.py                  # Week 3: Pandas DataFrames & groupby (tips)
│   ├── week_3_part_2.py                  # Week 3: Titanic survival case study
│   ├── week_4_part_1.py                  # Week 4: MCT, skewness & correlation tutorial
│   ├── week_4_part_2.py                  # Week 4: MCT & outlier exercises
│   ├── week_6_part_1.py                  # Week 6: File I/O (TXT, CSV, Excel, JSON)
│   ├── week_6_part_2.py                  # Week 6: Exception handling, pathlib & validation
│   ├── week_7_part_1.py                  # Week 7: Data cleaning & preprocessing
│   ├── week_7_part_2.py                  # Week 7: Matplotlib & Seaborn visualization
│   ├── week_8_part_1.py                  # Week 8: Linear regression (weight-height)
│   ├── week_8_part_2.py                  # Week 8: Student performance case study
│   ├── week_9_part_1.py                  # Week 9: Pickle model serialization (diabetes)
│   ├── week_9_part_2.py                  # Week 9: Air quality regression & pickle
│   └── week_10.py                        # Week 10: Gradio GUI deployment (diabetes)
└── README.md                             # repository overview and folder structure
```

---

## How to Run the Project

1. Install dependencies: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `gradio`.
2. Run [main.py](project/main.py) to clean the data, generate charts, train/evaluate models, and save `project/models/best_price_model.sav`:
   ```powershell
   python project/main.py
   ```
3. Launch the Gradio prediction interface ([app_gradio.py](project/app_gradio.py)):
   ```powershell
   python project/app_gradio.py
   ```
