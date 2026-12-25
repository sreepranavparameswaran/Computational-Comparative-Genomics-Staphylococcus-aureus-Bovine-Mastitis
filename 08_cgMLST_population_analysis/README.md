# cgMLST population analysis of Indian *Staphylococcus aureus* genomes

## Overview

Core-genome multilocus sequence typing (cgMLST) was used to investigate the population structure and relatedness of 198 *Staphylococcus aureus* genome sequences reported from India, including the 41 bovine mastitis-associated genomes sequenced in this study. The analysis was performed in BioNumerics v8.0 using the *S. aureus* scheme described in the publication, comprising 1,861 core loci.

The BioNumerics analysis generated a minimum spanning tree (MST) from the core-locus character data. The published tree contains 18 clades and highlights the human wound isolate *S. aureus* MUF256 as the central/root-associated reference point. Mastitis-associated isolates are indicated in red, and MUF256 is indicated in blue.

## Analysis workflow

1. Assemble the 198-genome population dataset and its accompanying isolate metadata.
2. Import the *S. aureus* cgMLST scheme and core-locus character data into BioNumerics v8.0.
3. Select the `wgMLST` experiment and the `Core loci` aspect.
4. Generate an MST using the exported BioNumerics network settings.
5. Review allele-distance relationships and network statistics.
6. Annotate the population tree using the isolate metadata, including isolation source, ST and CC information.
7. Prepare the final population-level interpretation and figure.

The documented BioNumerics network settings are available in `data/analysis_settings/bionumerics_mst_settings.tsv`.

## Key results reported in the publication

- 198 *S. aureus* genomes were included.
- 64 genomes were mastitis-associated and 122 were from human clinical specimens.
- The remaining genomes were reported from dogs, fish, shrimp, water and soil sediments.
- 40 sequence types and six clonal complexes were reported.
- The MST showed 18 clades.
- CC1 comprised 56 genomes, CC8 comprised 44 genomes, and CC97 comprised 18 genomes.
- All 18 Indian CC97 genomes in the analysis were mastitis-associated.
- Mastitis-associated genomes were distributed across 14 of the 18 clades.

See `RESULTS.md` for the detailed interpretation and `DATA_AUDIT.md` for differences between the source spreadsheet and the published text.

# References

1. BioNumerics. Applied Maths. Version 8.0. The study manuscript cites the BioNumerics resource at `www.applied-maths.com` (accessed 27 November 2021).
