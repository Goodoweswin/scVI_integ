# Project Workflow: Skin Aging Integration (scVI)

**Current Status**: 🟢 *Initiation / Setup*
**Objective**: Integrate single-cell RNA-seq data from multiple body sites (Arm, Back, Eyelid) to construct a comprehensive atlas of human skin aging.

## 📂 Project Structure
- `data/inte`: Root folder (Single-folder simplified structure).
- **Datasets**:
  - `GSE274955_Cleaned_QC_Scrublet.h5ad` (Arm/Back)
  - `HRA000395_Cleaned_QC_Scrublet.h5ad` (Eyelid)

## ✅ Task Checklist

### Phase 1: Setup & Preprocessing
- [ ] **Environment Setup**: Install scvi-tools, scanpy, leidenalg.
- [ ] **Data Ingest**: Load datasets and harmonize metadata columns (Age, Sex, Tissue).
- [ ] **Concatenation**: Merge anndata objects into a single raw object.
- [ ] **Feature Selection**: Identify Highly Variable Genes (HVGs) while preserving batch variance.

### Phase 2: Integration (scVI)
- [ ] **Model Setup**: Setup SCVI model with `batch_key` and other covariates (e.g., `%mito`).
- [ ] **Training**: Train SCVI model (Monitor ELBO loss).
- [ ] **Latent Representation**: Extract `X_scVI` and compute neighbors.
- [ ] **Evaluation**: Visualize UMAP (Batch correction vs. Bio conservation).

### Phase 3: Downstream Analysis
- [ ] **Clustering**: Leiden clustering on scVI latent space.
- [ ] **Annotation**: Assign cell types using canonical markers (*COL1A1*, *KRT1/10/14*, *MLANA*, etc.).
- [ ] **Aging Trajectories**: Compare Young vs. Old populations within cell types.
- [ ] **Export**: Save final integrated object and publication figures.

## 📝 Notes & Findings
- *[Date]*: Workspace initialized. Git tracking enabled.
