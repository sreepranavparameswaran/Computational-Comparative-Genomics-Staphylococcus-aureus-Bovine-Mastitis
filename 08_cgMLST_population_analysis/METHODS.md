# Methods: core-genome multilocus sequence typing and population analysis

## Dataset

Core-genome multilocus sequence typing (cgMLST) was performed on 198 *Staphylococcus aureus* genome sequences reported from India, including the 41 bovine mastitis-associated genomes sequenced in the study. The dataset was assembled to investigate the evolutionary relationships among bovine mastitis-associated, human-associated and other host-associated *S. aureus* genomes.

## cgMLST scheme and allele data

The analysis was performed using BioNumerics v8.0 (Applied Maths) with the *S. aureus* cgMLST scheme described in the publication, comprising 1,861 core loci. In the BioNumerics method report, the experiment is identified as `wgMLST`, the selected aspect is `Core loci`, and the data type is `character data`.

The file supplied as `Charachter data.txt` contains the locus header identifiers (`SAUR_1` through `SAUR_1861`, with `SAUR_169` absent) but contains no isolate-level rows. The file has therefore been retained as a source artifact, and the observed locus identifiers have been extracted to `data/scheme/core_locus_identifiers_from_character_header.tsv`. It should not be treated as the full character matrix.

## Clustering and minimum spanning tree

As described in the manuscript, clustering was performed using the categorical-difference coefficient method, and the minimum spanning tree (MST) was constructed using the unweighted pair group method with arithmetic mean (UPGMA) algorithm.

The accompanying BioNumerics method report records the network creation method as `Minimum Spanning Tree`. It also records the following settings:

- Identification policy: all taxa with zero inter-taxon distance were identified.
- Priority rule 1: maximum number of N-locus variants, with N = 1 and weight 10,000.
- Priority rule 2: maximum number of N-locus variants, with N = 2 and weight 10.
- The method report records that no warnings were generated.

The settings extracted from the report are tabulated in `data/analysis_settings/bionumerics_mst_settings.tsv`. The report does not separately state the categorical-difference coefficient or UPGMA setting, so those details are preserved as described in the publication rather than inferred from the abbreviated settings report.

## Tree interpretation and visualization

The cgMLST MST was interpreted with the accompanying isolate metadata. The published Figure 3 labels the clades and indicates the clonal complexes (CCs) or sequence types (STs) where a CC could not be assigned. Red nodes represent mastitis-associated *S. aureus* isolates, while the blue central node represents *S. aureus* MUF256.

MUF256 was reported as a human wound isolate from a diabetic foot ulcer, isolated in 2012 in Karnataka, India. It was assigned spa type t127, while its ST and CC could not be assigned. The published population analysis described 18 clades and reported that mastitis-associated isolates occurred in 14 of them.

## Network statistics

The supplied BioNumerics statistical-report image displays a total network length of 38,931.00. This value is transcribed into `results/network_statistics/network_statistics.tsv`. The screenshot does not specify a separate unit label; therefore, no additional unit is assigned in the tabulated result.

## Software

- BioNumerics v8.0 (Applied Maths).

The cgMLST analysis, clustering and MST construction were performed within BioNumerics. No command-line scripts are included for this section.
