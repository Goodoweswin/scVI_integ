# Single Cell Integration: Best Practices Checklist

Based on our session on skin aging integration, follow this checklist to prevent metadata, memory, and saving errors in future projects.

## 1. The Pre-Integration Audit (Crucial!)
*Before* concatenating `adata` objects, run this check on **each** individual dataset:

- [ ] **Unified Column Names**: Ensure critical covariates exist in *every* dataset with the *exact same name* (case-sensitive).
    - Example: Decide on `Donor_ID` vs `patient_id`. Rename them early: `adata.obs.rename(columns={'patient_id': 'Donor_ID'}, inplace=True)`.
- [ ] **Data Type Enforcement**:
    - **Categorical/Strings**: `Gender`, `Batch`, `Tissue`.
        - *Action*: `adata.obs['Gender'] = adata.obs['Gender'].astype(str).fillna('Unknown')`
    - **Numerics**: `Age`, `Mito_Percent`.
        - *Action*: `adata.obs['Age'] = pd.to_numeric(adata.obs['Age'], errors='coerce')`
        - *Why*: Mixed types (strings like "Unknown" mixed with numbers) crash `.write()` and block specific analyses.
- [ ] **Index Uniqueness**: Check `adata.obs_names.is_unique`.
    - *Action*: If False, run `adata.obs_names_make_unique()` *immediately*.

## 2. The Integration Loading Pattern
Instead of writing repetitive loading code, define a mapping dictionary and loop:

```python
# Configuration: {Name: {path: str, donor_col: str, age_col: str}}
config = {
    'GSE_X': {'path': '...', 'donor_col': 'patient_id', 'age_col': 'age'},
    'HRA_Y': {'path': '...', 'donor_col': 'DonorID',    'age_col': 'Age_yrs'},
}

adatas = []
for name, cfg in config.items():
    ad = sc.read_h5ad(cfg['path'])
    # Standardize IMMEDIATELY
    ad.obs['batch_key'] = name
    ad.obs['Donor'] = ad.obs[cfg['donor_col']] # Standardize name
    ad.obs['Age']   = pd.to_numeric(ad.obs[cfg['age_col']], errors='coerce')
    adatas.append(ad)

# Concatenate once
adata = anndata.concat(adatas, join='outer', label='dataset')
```

## 3. Memory Hygiene
- [ ] **Float64 is wasteful**: Single cell counts rarely exceed `2*10^9`.
    - *Action*: `adata.X = adata.X.astype(np.int32)` saves 50% RAM.
- [ ] **Sparse vs Dense**: Ensure `adata.X` is sparse (`scipy.sparse.csr_matrix`) if the dataset is large (>50k cells).

## 4. Metadata Enrichment Strategy
If you rely on external Excel sheets:
- [ ] **Map Early**: Don't wait until after concatenation. Map metadata to individual `adata` objects using `Donor_ID` as the key.
- [ ] **Check Coverage**: After mapping, assert that no NaNs were introduced:
    - `assert not adata.obs['gender'].isnull().any(), "Metadata mapping failed for some cells!"`

## 5. Saving Safety
- [ ] **Clean Object**: "Mixed-type" columns (objects) often cause save failures.
    - *Action*: Convert object columns to string before saving:
      ```python
      for col in adata.obs.select_dtypes(['object']).columns:
          adata.obs[col] = adata.obs[col].astype(str)
      ```
