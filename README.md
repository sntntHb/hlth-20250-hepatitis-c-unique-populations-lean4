# HLTH-20250: Pure Lean 4 Formal Resolution of HLTH-20250: Hepatitis C Management, Micro-Elimination, and Underserved Unique Populations

[![Verify Lean 4](https://github.com/sntntHb/hlth-20250-hepatitis-c-unique-populations-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20250-hepatitis-c-unique-populations-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25512775.svg)](https://doi.org/10.5281/zenodo.25512775)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20250** (Virginia Solitano, Maria Corina Plaz Torres, Nicola Pugliese, and Alessio Aghemo, *"Management and Treatment of Hepatitis C: Are There Still Unsolved Problems and Unique Populations?"*, *Viruses*, 2021, `doi:10.3390/v13061048`).

## Verification
```bash
lean -o HepatitisCUniquePopulationsResolution.olean HepatitisCUniquePopulationsResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25512775`](https://doi.org/10.5281/zenodo.25512775)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25512774`](https://doi.org/10.5281/zenodo.25512774)
