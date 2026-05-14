# Rencana Riset QSAR DPP4 — Klasifikasi Machine Learning

**Judul:** Pengembangan Model QSAR untuk Prediksi Inhibitor DPP4 Menggunakan Machine Learning Klasifikasi  
**Target Protein:** Dipeptidyl Peptidase-4 (DPP4) — ChEMBL ID: **CHEMBL284**  
**Indikasi:** Diabetes Mellitus Tipe 2  
**Pendekatan:** Ligand-Based QSAR | Binary Classification (Active / Inactive)

---

## 1. Latar Belakang

DPP4 (CD26) adalah enzim serin protease yang mendegradasi GLP-1 dan GIP, hormon inkretin pengatur glukosa darah. Inhibisi DPP4 memperpanjang aksi GLP-1 sehingga menurunkan kadar gula darah. Obat-obat golongan "gliptin" (sitagliptin, vildagliptin, saxagliptin) bekerja melalui mekanisme ini.

Model QSAR klasifikasi bertujuan memprediksi apakah suatu senyawa baru **aktif (inhibitor)** atau **tidak aktif** terhadap DPP4 berdasarkan struktur kimianya.

---

## 2. Alur Penelitian (Research Workflow)

```
[1] Akuisisi Dataset          →  ChEMBL + BindingDB
         ↓
[2] Kurasi & Preprocessing    →  Hapus duplikat, standarisasi SMILES, 
                                  label aktivitas (IC50 threshold 1000 nM)
         ↓
[3] Representasi Molekul      →  Fingerprint (Morgan/ECFP4, MACCS)
  (Feature Engineering)          Deskriptor 2D (RDKit, Mordred)
         ↓
[4] Analisis Dataset          →  EDA, distribusi kelas, korelasi fitur,
                                  penanganan imbalance (SMOTE/ADASYN)
         ↓
[5] Pemodelan ML              →  Random Forest, SVM, XGBoost,
                                  LightGBM, Extra Trees, kNN
         ↓
[6] Evaluasi Model            →  Akurasi, AUC-ROC, MCC, F1, Precision,
                                  Recall, cross-validation 5-fold
         ↓
[7] Interpretabilitas         →  Feature importance, SHAP values,
                                  applicability domain
         ↓
[8] Validasi Eksternal        →  External test set, literatur benchmark
         ↓
[9] Pelaporan & Publikasi     →  Visualisasi, tabel perbandingan model
```

---

## 3. Sumber Dataset

### Sumber Primer

| No | Sumber | URL | Keterangan |
|----|--------|-----|------------|
| 1 | **ChEMBL** | https://www.ebi.ac.uk/chembl/ | Database bioaktivitas utama. Target DPP4 = **CHEMBL284**. Download via API `chembl_webresource_client`. |
| 2 | **PubChem BioAssay** | https://pubchem.ncbi.nlm.nih.gov/bioassay/ | Cari dengan keyword "DPP4" atau "Dipeptidyl Peptidase 4". AID relevan: AID 602179, 588519. |
| 3 | **BindingDB** | https://www.bindingdb.org | Filter target "DPP-4". Download CSV. |

### Sumber Sekunder / Validasi

| No | Sumber | URL | Keterangan |
|----|--------|-----|------------|
| 4 | **ZINC20** | https://zinc20.docking.org | Library senyawa drug-like untuk virtual screening |
| 5 | **DrugBank** | https://go.drugbank.com | Data obat yang sudah disetujui (untuk benchmark) |
| 6 | **ExCAPE-DB** | https://solr.ideaconsult.net/search/excape/ | Dataset QSAR terstandarisasi |

### Cara Akuisisi Data ChEMBL (Metode yang Digunakan)

```python
from chembl_webresource_client.new_client import new_client

target = new_client.target
activity = new_client.activity

# Cari target DPP4
targets = target.search('DPP4')
# Target ID: CHEMBL284

# Ambil data bioaktivitas
activities = activity.filter(
    target_chembl_id='CHEMBL284',
    standard_type='IC50',
    relation='=',
    assay_type='B'
).only(['molecule_chembl_id', 'canonical_smiles',
        'standard_value', 'standard_units', 'standard_type'])
```

---

## 4. Definisi Label Aktivitas (Activity Threshold)

Berdasarkan praktik umum dalam literatur QSAR DPP4:

| Label | Kriteria | Nilai pIC50 |
|-------|----------|-------------|
| **Active (1)** | IC50 ≤ 1,000 nM | pIC50 ≥ 6.0 |
| **Inactive (0)** | IC50 > 1,000 nM | pIC50 < 6.0 |

> **Catatan:** Beberapa studi menggunakan threshold lebih ketat (IC50 ≤ 100 nM = aktif, IC50 ≥ 10,000 nM = tidak aktif) dan membuang data di "grey zone". Ini meningkatkan kualitas dataset namun mengurangi jumlah sampel.

---

## 5. Representasi Molekul (Fitur)

### 5.1 Fingerprint (Bit Vector)

| Fingerprint | Dimensi | Pustaka | Keterangan |
|-------------|---------|---------|------------|
| Morgan / ECFP4 | 2048 bit | RDKit | Paling umum digunakan dalam QSAR |
| MACCS Keys | 167 bit | RDKit | Substruktur terstandarisasi |
| RDKit Fingerprint | 2048 bit | RDKit | Topological fingerprint |

### 5.2 Deskriptor 2D

| Set Deskriptor | Jumlah Fitur | Pustaka |
|----------------|-------------|---------|
| RDKit 2D descriptors | ~200 | RDKit |
| Mordred descriptors | ~1826 | mordred |

**Rekomendasi:** Gunakan **Morgan ECFP4 (radius=2, nBits=2048)** sebagai baseline, lalu bandingkan dengan Mordred descriptors.

---

## 6. Model Machine Learning

| Model | Pustaka | Keterangan |
|-------|---------|------------|
| **Random Forest** | scikit-learn | Baseline utama QSAR, robust terhadap overfitting |
| **Extra Trees** | scikit-learn | Lebih cepat dari RF, variance rendah |
| **SVM (RBF kernel)** | scikit-learn | Baik untuk high-dimensional fingerprint |
| **XGBoost** | xgboost | Gradient boosting, sering terbaik |
| **LightGBM** | lightgbm | Lebih cepat dari XGBoost, baik untuk data besar |
| **k-NN** | scikit-learn | Baseline sederhana |
| **Logistic Regression** | scikit-learn | Baseline linear |

---

## 7. Metrik Evaluasi

Untuk dataset yang mungkin imbalanced:

| Metrik | Formula | Prioritas |
|--------|---------|-----------|
| **MCC** (Matthews Correlation Coefficient) | TP×TN - FP×FN / √... | ★★★★★ Terbaik untuk imbalanced |
| **AUC-ROC** | Area under ROC curve | ★★★★★ |
| **F1-Score** | 2×(Prec×Rec)/(Prec+Rec) | ★★★★ |
| **Precision** | TP/(TP+FP) | ★★★ |
| **Recall (Sensitivity)** | TP/(TP+FN) | ★★★ |
| **Accuracy** | (TP+TN)/Total | ★★ (menyesatkan bila imbalanced) |

**Threshold model baik (dari OECD/QSAR guidelines):**
- AUC-ROC > 0.80
- MCC > 0.50

---

## 8. Strategi Validasi

```
Total Dataset (misalnya 2000 senyawa)
         │
         ├── Training + Validation set (80%) = 1600 senyawa
         │         │
         │         └── 5-Fold Cross Validation (internal validation)
         │
         └── External Test set (20%) = 400 senyawa
                   │
                   └── Disimpan terpisah, tidak terlihat saat training
```

**Splitter yang direkomendasikan:**
- **Random split** (baseline)
- **Scaffold split** (Butina clustering) — Mencegah data leakage struktur serupa, lebih realistis

---

## 9. Penanganan Imbalanced Dataset

Jika rasio Active:Inactive > 1:3, gunakan salah satu:

1. **SMOTE** (Synthetic Minority Over-sampling Technique) — `imbalanced-learn`
2. **Class weight** — parameter `class_weight='balanced'` di scikit-learn
3. **ADASYN** — Adaptive Synthetic Sampling

---

## 10. Struktur Folder Proyek

```
hksa/
├── data/
│   ├── raw/            # Data mentah dari ChEMBL, BindingDB
│   ├── processed/      # Data terstandarisasi, fitur
│   └── external/       # External validation set
├── notebooks/
│   ├── 01_data_acquisition.ipynb     # Unduh data dari ChEMBL
│   ├── 02_data_preprocessing.ipynb   # Kurasi, standardisasi
│   ├── 03_feature_engineering.ipynb  # Hitung fingerprint/deskriptor
│   ├── 04_eda.ipynb                  # Exploratory Data Analysis
│   ├── 05_model_training.ipynb       # Latih semua model
│   ├── 06_model_evaluation.ipynb     # Evaluasi & perbandingan
│   └── 07_model_interpretation.ipynb # SHAP, feature importance
├── src/
│   ├── data/           # Modul akuisisi & preprocessing
│   ├── features/       # Modul kalkulasi fitur
│   ├── models/         # Modul training & evaluasi
│   └── visualization/  # Plotting utilities
├── models/saved/       # Model tersimpan (.pkl / .joblib)
├── reports/figures/    # Grafik, tabel hasil
├── docs/               # Dokumentasi penelitian
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 11. Referensi Kunci

1. Tropsha, A. (2010). Best Practices for QSAR Model Development, Validation, and Exploitation. *Molecular Informatics*, 29(6-7), 476-488.
2. Cherkasov, A. et al. (2014). QSAR Modeling: Where Have You Been? Where Are You Going To? *J. Med. Chem.*, 57(12), 4977-5010.
3. Wu, Z. et al. (2018). MoleculeNet: A Benchmark for Molecular Machine Learning. *Chem. Sci.*, 9, 513-530.
4. Landrum, G. (2023). RDKit Documentation. https://www.rdkit.org/docs/
5. OECD (2007). Guidance Document on the Validation of (Q)SAR Models. Series on Testing and Assessment No. 69.

---

## 12. Checklist Penelitian

- [ ] Dataset diunduh dari ChEMBL
- [ ] Data dikurasi (duplikat, salt stripping, standardisasi SMILES)
- [ ] Label aktivitas ditentukan (IC50 threshold)
- [ ] Fitur molekul dihitung (Morgan ECFP4)
- [ ] EDA dilakukan (distribusi kelas, chemical space)
- [ ] Data dibagi train/test (scaffold split)
- [ ] Model baseline dilatih (Random Forest, SVM)
- [ ] Hyperparameter tuning dilakukan
- [ ] Cross-validation 5-fold dijalankan
- [ ] Evaluasi pada external test set
- [ ] SHAP analysis dilakukan
- [ ] Hasil didokumentasikan

---

*Dibuat: Mei 2026 | Target: DPP4 CHEMBL284 | Task: Binary Classification QSAR*
