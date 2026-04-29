# Incoterms Distribution & FCA Trend Analysis
**Employer:** Air Logistics Group Canada | **Application #381**

## Overview
This project models incoterms portfolio distribution and FCA adoption trends for Air Logistics
Group Canada's specialized chemical and hazmat air freight operations.

## Methodology
- **Seed:** 1280 | **Chart Type:** E (Incoterms & Modal Split)
- Incoterms: FOB 30%, CIF 28%, DAP 20%, FCA 14%, EXW 5%, CPT 3%
- FCA trend: linspace(12.5, 23.0) over 24 months reflecting Incoterms 2020 shift
- Pie snapshot + trend line dual panel

## Key Findings
- FOB (30%) and CIF (28%) dominate, reflecting air freight export/import balance
- FCA share grew from 11.7% (M1) to 22.9% (M24) -- 96% relative increase
- DAP at 20% reflects door-to-door delivery commitments in hazmat logistics

## Relevance to Air Logistics Group Canada
Air Logistics Group's specialized chemical and dangerous goods air freight requires precise
incoterms risk allocation and cargo liability management. FCA growth trend analysis supports
commercial team strategy for containerized and specialized cargo quoting.

## Technical Stack
Python 3.x | NumPy (`default_rng`) | Matplotlib | Pie + trend line dual panel
