# spa Typing

## Overview

This directory contains the spa typing documentation and isolate-level results for the 41 *Staphylococcus aureus* genomes included in the study.

Spa typing was performed using the spaTyper v1.0 webserver provided by the Center for Genomic Epidemiology (CGE). The results workbook supplied for this project has been converted into a tab-delimited table for transparent review and reuse.

## Directory contents

```text
Spa_typing/
├── README.md
├── METHODS.md
├── RESULTS.md
├── CITATIONS.md
├── data/
│   ├── spa_typing_results_41_isolates.tsv
│   └── spa_type_distribution_from_workbook.tsv
└── scripts/
    └── summarize_spa_types.py
```

## Data files

- `data/spa_typing_results_41_isolates.tsv`: isolate-level spa typing results, including spa type, repeat profile, contig, position and orientation.
- `data/spa_type_distribution_from_workbook.tsv`: counts of each spa type calculated directly from the supplied `Results.xlsx` workbook.

The value `unknown` is retained for isolates for which no spa type was assigned in the supplied workbook. It is not converted into a spa type.
