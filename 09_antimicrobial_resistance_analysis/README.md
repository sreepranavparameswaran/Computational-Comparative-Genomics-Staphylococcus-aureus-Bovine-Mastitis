# Antimicrobial resistance analysis

## Analysis overview

1. SCCmecFinder v1.2 was used to screen all 41 genomes for *mecA* and *mecC*.
2. RGI, using CARD default parameters, was used to identify AMR-associated genes.
3. Gene presence/absence patterns were summarised by isolate, ST and CC.
4. The published isolate-level gene distribution figure is retained under `01_figures/`.

## Main findings

- No *mecA* or *mecC* was detected; all 41 isolates were classified as MSSA.
- RGI identified 17 AMR-associated genes.
- *arlR*, *mepR*, *norA* and *mgrA* were detected in all 41 genomes.
- *lmrS* was detected in 40 genomes and was absent from BP9.

# Methods: Antimicrobial resistance analysis

## Overview

Antimicrobial resistance (AMR) determinants were investigated in the 41 mastitis-associated *Staphylococcus aureus* genome sequences using SCCmecFinder v1.2 and the Resistance Gene Identifier (RGI) of the Comprehensive Antibiotic Resistance Database (CARD).

## Screening for methicillin-resistance determinants

The presence of the *mecA* and *mecC* genes was screened across all 41 genome sequences using SCCmecFinder v1.2. The screening was used to assess the occurrence of the principal methicillin-resistance determinants and to support the methicillin-susceptible or methicillin-resistant classification of the isolates.

## Identification of antimicrobial resistance genes

AMR-associated genes were identified using the Resistance Gene Identifier (RGI) against the Comprehensive Antibiotic Resistance Database (CARD). RGI was run using its default parameters. The resulting gene calls were examined across the 41 genomes to determine the distribution of detected resistance-associated determinants among the isolates and their corresponding sequence types (STs) and clonal complexes (CCs).

## Software and database

- SCCmecFinder v1.2, Center for Genomic Epidemiology.
- Resistance Gene Identifier (RGI), Comprehensive Antibiotic Resistance Database (CARD), using default parameters.
