# HLTH-20250: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20250: Hepatitis C Management, Micro-Elimination, and Underserved Unique Populations

[![Verify Lean 4](https://github.com/sntntHb/hlth-20250-hepatitis-c-unique-populations-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20250-hepatitis-c-unique-populations-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25512775.svg)](https://doi.org/10.5281/zenodo.25512775)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20250** (Virginia Solitano, Maria Corina Plaz Torres, Nicola Pugliese, and Alessio Aghemo, *"Management and Treatment of Hepatitis C: Are There Still Unsolved Problems and Unique Populations?"*, *Viruses*, 2021, `doi:10.3390/v13061048`).

## Verification
```bash
lean -o HepatitisCUniquePopulationsResolution.olean HepatitisCUniquePopulationsResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25512775`](https://doi.org/10.5281/zenodo.25512775)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25512774`](https://doi.org/10.5281/zenodo.25512774)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
