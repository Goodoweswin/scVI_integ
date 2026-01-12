import scanpy as sc
import scvi
import pandas as pd
import warnings

# --- 1. Settings & Config ---
warnings.filterwarnings("ignore")
sc.set_figure_params(dpi=150, frameon=False, vector_friendly=True)
scvi.settings.seed = 42

print("🚀 Starting Skin Aging Integration Pipeline...")

# --- 2. Load Data ---
# Paths (Verify these in your 'data/inte' folder)
path_gse = "GSE274955_Cleaned_QC_Scrublet.h5ad"
path_hra = "HRA000395_Cleaned_QC_Scrublet.h5ad"

print(f"Loading {path_gse}...")
adata_gse = sc.read_h5ad(path_gse)
adata_gse.obs['dataset'] = 'GSE274955'

print(f"Loading {path_hra}...")
adata_hra = sc.read_h5ad(path_hra)
adata_hra.obs['dataset'] = 'HRA000395'

# --- 3. Harmonize Metadata (CRITICAL STEP) ---
# We need strictly matching columns for integration
# TODO: Inspect adata.obs columns and map to 'batch', 'age_group', 'tissue'
print("\n--- Metadata Check ---")
print("GSE Columns:", adata_gse.obs.columns[:5])
print("HRA Columns:", adata_hra.obs.columns[:5])

# Placeholder for harmonization logic
# adata_gse.obs['batch'] = ...
# adata_hra.obs['batch'] = ...

# --- 4. Concatenate ---
# adata = adata_gse.concatenate(adata_hra, batch_key='batch_integration')

# --- 5. Preprocessing for scVI ---
# sc.pp.filter_genes(adata, min_counts=3)
# sc.pp.highly_variable_genes(adata, n_top_genes=3000, batch_key="dataset", subset=True)
# scvi.model.SCVI.setup_anndata(adata, batch_key="dataset")

# --- 6. Train Model ---
# model = scvi.model.SCVI(adata)
# model.train()

# --- 7. Save ---
# model.save("my_scvi_model/")
print("\n⚠️ Script is a template. Inspect columns above and uncomment harmonization steps.")
