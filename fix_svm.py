import json

nb_path = r'D:\personal\mita\hksa\notebooks\05_model_training.ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

OLD = (
    "    'SVM (RBF)': make_model(\n"
    "        SVC(kernel='rbf', C=1.0, class_weight='balanced',\n"
    "            probability=True, random_state=RANDOM_STATE),\n"
    "        scale=True\n"
    "    ),"
)

NEW = (
    "    # SVM Linear menggantikan RBF: jauh lebih cepat untuk high-dim fingerprint\n"
    "    # SVC(rbf) O(n^2~3) bisa berjam-jam; LinearSVC O(n) hanya detik\n"
    "    'SVM (Linear)': make_model(\n"
    "        LinearSVC(C=1.0, class_weight='balanced', max_iter=2000,\n"
    "                  random_state=RANDOM_STATE),\n"
    "        scale=True\n"
    "    ),"
)

fixed = False
for cell in nb['cells']:
    if cell.get('cell_type') == 'code':
        src = ''.join(cell.get('source', []))
        if "'SVM (RBF)'" in src and "SVC(kernel='rbf'" in src:
            new_src = src.replace(OLD, NEW)
            # Also update the import: add LinearSVC if not present
            if 'LinearSVC' not in new_src:
                new_src = new_src.replace(
                    'from sklearn.svm import SVC',
                    'from sklearn.svm import SVC, LinearSVC'
                )
            cell['source'] = list(new_src)
            cell['outputs'] = []
            cell['execution_count'] = None
            fixed = True
            break

# Also fix the import cell if LinearSVC not there
for cell in nb['cells']:
    if cell.get('cell_type') == 'code':
        src = ''.join(cell.get('source', []))
        if 'from sklearn.svm import SVC' in src and 'LinearSVC' not in src:
            new_src = src.replace(
                'from sklearn.svm import SVC',
                'from sklearn.svm import SVC, LinearSVC'
            )
            cell['source'] = list(new_src)
            cell['outputs'] = []
            cell['execution_count'] = None

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print('Fixed!' if fixed else 'ERROR: pattern tidak cocok')
