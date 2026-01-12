# Data Dictionary & Metadata

## 1. Dataset: GSE274955
- **Source**: Human Skin (Arm, Back).
- **Condition**: Aging (Chronological + Photoaging).
- **Groups**:
  - **Young**: ~23 years.
  - **Middle**: ~53 years.
  - **Old**: ~85 years.
- **File**: `GSE274955_Cleaned_QC_Scrublet.h5ad`
- **Key Columns Needed**: 
  - `age` / `age_group`
  - `tissue` / `site`
  - `sample_id` (Batch)

## 2. Dataset: HRA000395
- **Source**: Human Skin (Eyelid).
- **Condition**: Chronological Aging.
- **Groups**:
  - **Young**: 18-23 years.
  - **Middle**: 44-48 years.
  - **Old**: 70-76 years.
- **File**: `HRA000395_Cleaned_QC_Scrublet.h5ad`
- **Key Columns Needed**:
  - `donor_age`
  - `Library` / `Batch`

## 3. Integration Target (Harmony/scVI)
- **Batch Key**: Must be unique across datasets. likely need to combine `Dataset_ID` + `Sample_ID` to create a globally unique `batch` column.
- **Biological Covariates**: `Age_Group`, `Sex`, `Anatomical_Site`.

## 4. Cell Type Markers (Reference)
- **Fibroblasts**: *COL1A1, COL1A2, DCN, LUM*
- **Keratinocytes (Basal)**: *KRT14, KRT5, TP63*
- **Keratinocytes (Suprabasal)**: *KRT1, KRT10, IVL*
- **Melanocytes**: *MLANA, TYR, PMEL*
- **Endothelial**: *PECAM1, VWF, CLDN5*
- **Immune**: *PTPRC (CD45), CD3D, CD68, CD163*
