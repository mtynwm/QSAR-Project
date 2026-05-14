# Copilot Instructions — QSAR DPP4 Project

## Project Overview

This is a **ligand-based QSAR (Quantitative Structure-Activity Relationship)** research project.
The goal is to build binary classification models that predict whether a chemical compound
is an **active inhibitor** of **DPP4 (Dipeptidyl Peptidase-4)** — a validated drug target for
**Type 2 Diabetes Mellitus**.

- **Target protein:** DPP4 | ChEMBL ID: CHEMBL284
- **Task:** Binary classification — Active (IC50 ≤ 1000 nM) vs Inactive (IC50 > 1000 nM)
- **Dataset source:** ChEMBL bioactivity database
- **Primary evaluation metrics:** MCC (Matthews Correlation Coefficient) and AUC-ROC
  (preferred over accuracy due to class imbalance)

---

## Prerequisites & One-Time Setup

### 1. Install Python 3.13+
Download from https://www.python.org/downloads/ — check **"Add Python to PATH"** during install.

Verify:
```bash
python --version
# Expected: Python 3.13.x or higher
```

### 2. Install VS Code Extensions
When you open this project in VS Code, a popup will appear:
**"Do you want to install the recommended extensions for this repository?"** → click **Install**.

If the popup doesn't appear: `Ctrl+Shift+P` → **Extensions: Show Recommended Extensions** → install all.

Required extensions:
| Extension | Purpose |
|---|---|
| Python (`ms-python.python`) | Python language support, run `.py` files |
| Pylance (`ms-python.vscode-pylance`) | IntelliSense, autocomplete, type checking |
| Jupyter (`ms-toolsai.jupyter`) | Open and run all `.ipynb` notebooks |
| Jupyter Notebook Renderers (`ms-toolsai.jupyter-renderers`) | Render Plotly charts and SHAP plots |
| Rainbow CSV (`mechatroner.rainbow-csv`) | Color-coded column view for `.csv` files |
| Excel Viewer (`GrapeCity.gc-excelviewer`) | Table/grid view for `.csv` files |
| Markdown Preview Enhanced (`shd101wyy.markdown-preview-enhanced`) | Rich Markdown preview with math, diagrams, and export |

### 3. Create & Activate Virtual Environment
Open the integrated terminal in VS Code (`Ctrl+`` ` ```) and run:

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.venv\Scripts\Activate.ps1

# Activate (Windows CMD)
.venv\Scripts\activate.bat
```

You'll see `(.venv)` at the start of the terminal prompt when it's active.

### 4. Install All Dependencies
```bash
pip install -r requirements.txt
```

This installs all packages including RDKit, scikit-learn, XGBoost, LightGBM, SHAP, and Jupyter.

> **If RDKit installation fails via pip**, use Conda as a fallback:
> ```bash
> conda create -n hksa python=3.13
> conda activate hksa
> conda install -c conda-forge rdkit
> pip install -r requirements.txt
> ```

### 5. Select the Python Kernel in VS Code
1. Open any `.ipynb` notebook
2. Click the kernel selector in the top-right corner of the notebook
3. Select **Python Environments** → choose `.venv (Python 3.13.x)`

This is set automatically for new notebooks via `.vscode/settings.json`.

---

## How to Run the Project

Run the notebooks **in order**, from 01 to 07. Each notebook depends on outputs from the previous one.

| # | Notebook | What It Does | Outputs |
|---|---|---|---|
| 01 | `01_data_acquisition.ipynb` | Downloads bioactivity data from ChEMBL API | `data/raw/dpp4_chembl_raw.csv` |
| 02 | `02_data_preprocessing.ipynb` | Curates data, standardizes SMILES, assigns Active/Inactive labels | `data/processed/dpp4_curated.csv` |
| 03 | `03_feature_engineering.ipynb` | Computes Morgan (ECFP4), MACCS fingerprints, RDKit 2D descriptors | `data/processed/features_*.csv` |
| 04 | `04_eda.ipynb` | Exploratory analysis: class distribution, chemical space, feature correlation | Plots in `reports/figures/` |
| 05 | `05_model_training.ipynb` | Trains Random Forest, SVM (Linear), XGBoost, LightGBM, Extra Trees, k-NN with 5-fold CV | `models/saved/*.joblib`, `reports/cv_results.csv` |
| 06 | `06_model_evaluation.ipynb` | Compares models on test set: MCC, AUC-ROC, F1, Precision, Recall | `reports/test_results.csv`, `reports/final_model_comparison.csv` |
| 07 | `07_model_interpretation.ipynb` | SHAP values, feature importance, applicability domain analysis | Plots in `reports/figures/` |

To run a notebook: open it → `Ctrl+Shift+P` → **Jupyter: Run All Cells** (or click **Run All** in the toolbar).

> **Already processed data is included.** If you don't want to re-download from ChEMBL (notebook 01),
> you can skip to notebook 04 — all processed files exist in `data/processed/`.

---

## How to View Each File Type

| File type | Extension | How to open in VS Code |
|---|---|---|
| Notebooks | `.ipynb` | Click file → opens in Jupyter editor (requires Jupyter extension) |
| Python scripts | `.py` | Click file → opens in editor with syntax highlighting |
| Data tables | `.csv` | Right-click → **Open With** → **Excel Viewer** for grid view; or open normally for Rainbow CSV highlighting |
| Documentation | `.md` | Open file → press `Ctrl+Shift+V` for rendered Markdown preview |
| NumPy arrays | `.npy` | Binary files — load inside a notebook: `import numpy as np; np.load('path/to/file.npy')` |
| Saved models | `.joblib` | Binary files — load inside a notebook: `import joblib; model = joblib.load('path/to/model.joblib')` |

---

## Project Structure

```
hksa/
├── .github/
│   └── copilot-instructions.md   # This file
├── .vscode/
│   ├── extensions.json           # Recommended VS Code extensions
│   └── settings.json             # Project-level VS Code settings
│
├── data/
│   ├── raw/                      # Original ChEMBL download (do not modify)
│   │   ├── dpp4_chembl_raw.csv   # Raw ChEMBL bioactivity records
│   │   └── dpp4_chembl_nm.csv    # Filtered to nM unit records
│   ├── processed/                # Cleaned data and feature matrices
│   │   ├── dpp4_curated.csv      # Curated dataset with Active/Inactive labels
│   │   ├── features_morgan_ecfp4.csv  # Morgan ECFP4 fingerprint matrix (2048-bit)
│   │   ├── features_maccs.csv    # MACCS keys fingerprint matrix (167-bit)
│   │   ├── features_rdkit2d.csv  # RDKit 2D molecular descriptors
│   │   ├── train_idx.npy         # Training set indices (numpy array)
│   │   └── test_idx.npy          # Test set indices (numpy array)
│   └── external/                 # External validation set (reserved)
│
├── notebooks/                    # All analysis logic lives here (run in order 01→07)
│   ├── 01_data_acquisition.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_eda.ipynb
│   ├── 05_model_training.ipynb
│   ├── 06_model_evaluation.ipynb
│   └── 07_model_interpretation.ipynb
│
├── models/
│   └── saved/                    # Trained models saved as .joblib files
│       ├── random_forest.joblib
│       ├── svm_linear.joblib
│       ├── xgboost.joblib
│       ├── lightgbm.joblib
│       ├── extra_trees.joblib
│       ├── k-nn.joblib
│       └── logistic_regression.joblib
│
├── reports/
│   ├── cv_results.csv            # 5-fold cross-validation results per model
│   ├── test_results.csv          # Final test set evaluation results
│   ├── final_model_comparison.csv # Side-by-side model comparison table
│   └── figures/                  # All generated plots and visualizations
│
├── src/                          # Reserved for future Python modules (currently empty)
│   ├── data/
│   ├── features/
│   ├── models/
│   └── visualization/
│
├── docs/
│   └── research_plan.md          # Full research plan and methodology documentation
│
├── fix_svm.py                    # Utility: patches notebook 05 to use LinearSVC instead of SVC(rbf)
├── requirements.txt              # All Python dependencies
└── README.md                     # Project overview and quick-start guide
```

---

## Data Schemas

### `data/processed/dpp4_curated.csv`
The master curated dataset. One row per compound.

| Column | Type | Description |
|---|---|---|
| `molecule_chembl_id` | string | ChEMBL compound identifier |
| `smiles` | string | Canonical SMILES string |
| `IC50_nM` | float | IC50 value in nanomolar |
| `pIC50` | float | –log10(IC50_nM / 1e9) |
| `label` | int | **1 = Active** (IC50 ≤ 1000 nM), **0 = Inactive** (IC50 > 1000 nM) |
| `n_measurements` | int | Number of ChEMBL measurements aggregated |
| `lipinski_ok` | bool | Passes Lipinski Rule of Five |

### `data/processed/features_morgan_ecfp4.csv`
2048-bit Morgan circular fingerprints (radius=2). **Primary feature set used for all models.**

- Feature columns: `ECFP4_0` … `ECFP4_2047` (2048 binary columns)
- Metadata columns: `molecule_chembl_id`, `smiles`, `label`
- Total columns: 2051

### `data/processed/features_maccs.csv`
167-bit MACCS structural keys.

- Feature columns: `MACCS_0` … `MACCS_166` (167 binary columns)
- Metadata columns: `molecule_chembl_id`, `smiles`, `label`
- Total columns: 170

### `data/processed/features_rdkit2d.csv`
RDKit 2D molecular descriptors (continuous values, not binary).

- Feature columns: RDKit descriptor names (e.g., `MaxAbsEStateIndex`, `qed`, `MolWt`, …)
- Metadata columns: `molecule_chembl_id`, `smiles`, `label`
- Total columns: 220

### `data/processed/train_idx.npy` / `test_idx.npy`
Integer arrays of row indices into any feature CSV. Used to ensure identical train/test splits across all notebooks.

---

## Standard Code Patterns

### Loading features and applying train/test split
```python
import pandas as pd
import numpy as np

# Load feature matrix (swap filename for maccs or rdkit2d as needed)
df = pd.read_csv('data/processed/features_morgan_ecfp4.csv')

feature_cols = [c for c in df.columns if c.startswith('ECFP4_')]
X = df[feature_cols].values   # shape (n_compounds, 2048)
y = df['label'].values        # 0 = Inactive, 1 = Active

# Apply pre-saved split indices — always use these, never re-split
train_idx = np.load('data/processed/train_idx.npy')
test_idx  = np.load('data/processed/test_idx.npy')

X_train, X_test = X[train_idx], X[test_idx]
y_train, y_test = y[train_idx], y[test_idx]
```

> Feature column prefixes by file:
> - `features_morgan_ecfp4.csv` → filter by `c.startswith('ECFP4_')`
> - `features_maccs.csv` → filter by `c.startswith('MACCS_')`
> - `features_rdkit2d.csv` → exclude `['molecule_chembl_id', 'smiles', 'label']`

### Loading a saved model
```python
import joblib

model = joblib.load('models/saved/random_forest.joblib')
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]  # probability of Active class
```

### Key constants (used in all notebooks)
```python
RANDOM_STATE   = 42          # fixed seed for all stochastic operations
IC50_THRESHOLD = 1000        # nM — compounds ≤ this value are labelled Active (1)
```

---

## Current Model Performance (Test Set)

Best model by **MCC** (primary metric): **Random Forest**  
Best model by **AUC-ROC**: **Random Forest**

| Model | Accuracy | AUC-ROC | F1 | Precision | Recall | MCC |
|---|---|---|---|---|---|---|
| **Random Forest** | 0.950 | **0.976** | 0.969 | 0.951 | 0.988 | **0.843** |
| Extra Trees | 0.948 | 0.976 | 0.968 | 0.950 | 0.986 | 0.835 |
| k-NN | 0.945 | 0.945 | 0.966 | 0.963 | 0.968 | 0.832 |
| SVM (Linear) | 0.937 | — | 0.960 | 0.966 | 0.954 | 0.811 |
| LightGBM | 0.916 | 0.966 | 0.946 | 0.963 | 0.929 | 0.759 |
| XGBoost | 0.915 | 0.964 | 0.946 | 0.959 | 0.933 | 0.752 |
| Logistic Regression | 0.894 | 0.948 | 0.932 | 0.948 | 0.917 | 0.693 |

> SVM (Linear) AUC-ROC is missing because `LinearSVC` does not output calibrated probabilities by default.
> MCC is the primary ranking metric — it is more robust than accuracy under class imbalance.

---

## Tech Stack & Key Libraries

| Library | Version | Role |
|---|---|---|
| `rdkit` | ≥2026.3.1 | Molecular fingerprints, SMILES parsing, 2D descriptors |
| `scikit-learn` | ≥1.4 | ML models (SVM, Random Forest, k-NN, Logistic Regression), preprocessing, metrics |
| `xgboost` | ≥2.0 | XGBoost gradient boosting classifier |
| `lightgbm` | ≥4.3 | LightGBM gradient boosting classifier |
| `imbalanced-learn` | ≥0.12 | SMOTE / ADASYN for handling class imbalance |
| `shap` | ≥0.45 | SHAP values for model interpretability |
| `chembl-webresource-client` | ≥0.10.9 | ChEMBL REST API client for data acquisition |
| `pandas` | ≥2.1 | Data manipulation and analysis |
| `numpy` | ≥1.26 | Numerical computing, array operations |
| `matplotlib` / `seaborn` | ≥3.8 / ≥0.13 | Static plots and statistical visualizations |
| `plotly` | ≥5.18 | Interactive charts (rendered in Jupyter via jupyter-renderers) |
| `joblib` | ≥1.3 | Model serialization (save/load `.joblib` files) |

> **Note:** `mordred` is **not used** in this project — it is incompatible with numpy 2.x.
> RDKit 2D descriptors are used as a replacement (see notebook 03).

---

## Domain Vocabulary

| Term | Definition |
|---|---|
| **QSAR** | Quantitative Structure-Activity Relationship — mathematical models linking molecular structure to biological activity |
| **DPP4** | Dipeptidyl Peptidase-4 — a serine protease enzyme; inhibiting it is a treatment strategy for Type 2 Diabetes |
| **IC50** | Half-maximal inhibitory concentration — lower = more potent; threshold used here: ≤ 1000 nM = Active |
| **SMILES** | Simplified Molecular Input Line Entry System — a text notation for representing molecular structures |
| **Fingerprint** | Binary vector encoding the presence/absence of structural fragments in a molecule |
| **Morgan / ECFP4** | Circular fingerprint algorithm (radius=2) producing a 2048-bit vector; captures local chemical environments |
| **MACCS keys** | 167 predefined structural keys; each bit flags whether a specific substructure is present |
| **MCC** | Matthews Correlation Coefficient — robust classification metric for imbalanced datasets; range [-1, +1] |
| **AUC-ROC** | Area Under the Receiver Operating Characteristic curve — measures discrimination ability across all thresholds |
| **SHAP** | SHapley Additive exPlanations — game-theory-based method for explaining individual model predictions |
| **Applicability Domain** | The chemical space in which the model's predictions are considered reliable |
| **ChEMBL** | Large-scale bioactivity database maintained by EMBL-EBI |

---

## Coding Conventions

- **Notebooks are the primary logic.** All data processing, modeling, and analysis code lives in `notebooks/`.
  The `src/` directory is reserved for future refactoring into reusable Python modules — do not import from it.
- **Fixed random seed.** All stochastic operations use `RANDOM_STATE = 42` for reproducibility.
- **Model persistence.** Trained models are saved with `joblib.dump()` and loaded with `joblib.load()`.
  File path convention: `models/saved/<model_name>.joblib`.
- **Feature matrix convention.** Feature CSV files follow the pattern `data/processed/features_<descriptor_type>.csv`.
  Rows = compounds, columns = descriptor bits/values, plus a `smiles` and `label` column.
- **Train/test split.** Indices are stored in `data/processed/train_idx.npy` and `test_idx.npy`
  to ensure identical splits across all notebooks.
- **SVM choice.** `LinearSVC` is used instead of `SVC(kernel='rbf')` because ECFP4 fingerprints
  are high-dimensional (2048 features) — LinearSVC is O(n) vs O(n²~³) for RBF, making it
  orders of magnitude faster with no significant accuracy trade-off.
- **No mordred.** Do not suggest importing or installing `mordred` — it is incompatible with numpy 2.x.
  Use `rdkit.Chem.Descriptors` instead.
