# QSAR DPP4 Research Project

## Deskripsi
Model QSAR berbasis Machine Learning untuk prediksi inhibitor DPP4 (Dipeptidyl Peptidase-4) — target terapi Diabetes Mellitus Tipe 2.

**Target:** DPP4 | ChEMBL ID: CHEMBL284  
**Task:** Binary Classification (Active vs Inactive)  
**Threshold:** IC50 ≤ 1000 nM = Active

## Setup Environment

```bash
# Buat virtual environment
python -m venv .venv

# Aktifkan (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Struktur Proyek

```
hksa/
├── data/raw/           # Data mentah ChEMBL
├── data/processed/     # Data bersih + fitur
├── data/external/      # External validation set
├── notebooks/          # Jupyter notebooks (01-07)
├── src/                # Source code modul
├── models/saved/       # Model tersimpan
├── reports/figures/    # Visualisasi hasil
└── docs/               # Dokumentasi & rencana riset
```

## Alur Penelitian

Lihat [docs/research_plan.md](docs/research_plan.md) untuk rencana lengkap.

1. `notebooks/01_data_acquisition.ipynb` — Unduh data ChEMBL
2. `notebooks/02_data_preprocessing.ipynb` — Kurasi & standardisasi
3. `notebooks/03_feature_engineering.ipynb` — Fingerprint & deskriptor
4. `notebooks/04_eda.ipynb` — Exploratory Data Analysis
5. `notebooks/05_model_training.ipynb` — Training semua model
6. `notebooks/06_model_evaluation.ipynb` — Evaluasi & perbandingan
7. `notebooks/07_model_interpretation.ipynb` — SHAP & interpretasi

## Referensi
- ChEMBL: https://www.ebi.ac.uk/chembl/target_report_card/CHEMBL284/
- RDKit: https://www.rdkit.org
