# Student Performance Prediction

A beginner-friendly **Python data science** project: predict whether a student **passes or fails** from study habits and past grades, using a small sample dataset and classic machine learning models.

## Project overview

- **Problem:** Binary classification — `pass` is `1` (pass) or `0` (fail).
- **Inputs (features):** study hours, attendance, previous marks, sleep hours, assignments completed.
- **Models:** **Logistic Regression** (with feature scaling) and **Decision Tree**.
- **Evaluation:** Test-set **accuracy**, **confusion matrices**, and a small table of **actual vs predicted** labels.

The dataset is **synthetic** (made for learning) and is stored as `data/student_data.csv`. You can regenerate it anytime with the script in `src/`.

## Tools used

| Tool | Purpose |
|------|---------|
| **Python 3** | Language |
| **pandas** | Load, explore, and prepare tabular data |
| **numpy** | Numeric arrays and helpers |
| **matplotlib** | Plots |
| **seaborn** | Statistical visualizations (heatmaps, boxplots, etc.) |
| **scikit-learn** | Train/test split, models, metrics |
| **Jupyter** | Interactive notebook workflow |

## Project structure

```
├── data/
│   └── student_data.csv      # Sample dataset (included)
├── notebook/
│   └── student_performance_prediction.ipynb   # Main tutorial notebook
├── src/
│   └── generate_sample_data.py   # Regenerate the CSV (optional)
├── requirements.txt
└── README.md
```

## How to run

### 1. Clone or download this project

If you use Git:

```bash
git clone https://github.com/Ale-chamada/student-performance-prediction
cd student-performance-prediction
```

### 2. Create a virtual environment (recommended)

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. (Optional) Regenerate the dataset

The repository already includes `data/student_data.csv`. To recreate the same file:

```bash
python src/generate_sample_data.py
```

### 5. Open the notebook

From the **project root** (the folder that contains `data/` and `notebook/`):

```bash
jupyter notebook
```

Open `notebook/student_performance_prediction.ipynb` and run all cells (**Cell → Run All**).

> The notebook looks for `data/student_data.csv` from the project root, or one level up if you launched Jupyter from inside `notebook/`.

## Results (what to expect)

After running the notebook you will see:

- Summary statistics and plots (distributions, correlations, boxplots by pass/fail).
- **Train/test split** (80% / 20%) with stratified sampling on `pass`.
- **Test accuracy** for Logistic Regression and Decision Tree, compared in a small table.
- **Confusion matrices** (2×2, labels 0 = fail, 1 = pass) for both models.
- A **sample table** of actual vs predicted labels on part of the test set.

With the **included** `student_data.csv` and `random_state=42` for the split, a typical run is around **91% test accuracy** for Logistic Regression and **89%** for the Decision Tree — your numbers may differ slightly if you regenerate the CSV.

Because the data are synthetic, littleand small, treat metrics as **learning exercises**, not real-world performance claims.

## Future improvements

- Collect **real** (anonymized) student data and document ethics/consent.
- Try other models (e.g. Random Forest, gradient boosting) and **cross-validation**.
- Handle **class imbalance** if fail/pass counts are very uneven (resampling, class weights).
- Tune **hyperparameters** (tree depth, regularization for logistic regression).
- Add **SHAP** or feature importances for interpretability.
- Deploy a simple **API** or **Streamlit** app for interactive predictions.

## License

Use this project freely for learning and teaching. If you reuse it, citing the repo is appreciated.
