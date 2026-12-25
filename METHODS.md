# Methods

## 1. Whole-genome sequencing, read processing, assembly and annotation

Forty-one bovine mastitis-associated *Staphylococcus aureus* isolates were included. The isolates represented 34 cattle and seven buffalo samples, five Indian states, clinical/subclinical disease categories, and urban, town/suburban, and village settings. Genomic DNA was extracted using the Qiagen DNeasy Blood and Tissue Kit. RNA-free DNA was used for library preparation and sequencing on the Illumina NextSeq 500 platform.

Adapter sequences were trimmed using Trimmomatic. High-quality adapter-free reads were assembled de novo using SPAdes v3.11.1. Draft genome sequences were annotated using the RAST server. The article reports a minimum mean sequencing coverage of 100× and draft assemblies of 26–132 contigs.

## 2. Re-annotation and pan-genome analysis

All genome sequences were re-annotated using Prokka v1.14.6. The resulting GFF3 files were used as input for pan-genome analysis using Roary v3.13.0 and BPGA.

The publication classified gene families into core, soft-core, shell and cloud categories according to their occurrence across the 41 genomes. Figure 1 reports 1,878 core genes, 215 soft-core genes, 717 shell genes and 1,550 cloud genes.

## 3. In-silico MLST and clonal-complex assignment

In-silico MLST was performed using the MLST v2.0 webserver, based on the seven *S. aureus* housekeeping genes: `arcC`, `aroE`, `glpF`, `gmk`, `pta`, `tpi` and `yqi`. Allelic profiles were compared with PubMLST to determine sequence types. Globally optimized eBURST analysis was performed using Phyloviz v2.0 to cluster sequence types into clonal complexes.

## 4. Core-genome MLST population analysis

cgMLST was performed in BioNumerics v8.0 using the *S. aureus* scheme based on 1,861 core loci. The dataset contained 198 *S. aureus* genome sequences reported from India, including the 41 study genomes. Clustering used the categorical-difference coefficient method, and a minimum spanning tree was constructed using the unweighted pair group method with arithmetic mean (UPGMA) algorithm.

## 5. spa typing

Staphylococcal protein A (`spa`) typing was performed using the spaTyper v1.0 webserver of the Center for Genomic Epidemiology.

## 6. Reference-based SNP phylogeny

The whole-genome SNP-based phylogenetic analysis was performed using CSI Phylogeny v1.4. The 41 study genomes were mapped against the *S. aureus* K5 reference genome (NCBI accession NZ_CP020656.1) using BWA v0.7.2.

Genome coverage was calculated using `genomeCoverageBed` from BEDTools v2.16.2. SNPs were called using the `mpileup` function from SAMtools v0.1.18. The filtering criteria reported in the paper were:

| Criterion | Threshold |
|---|---:|
| Minimum depth at SNP positions | 10× |
| Minimum relative depth | 10% |
| Minimum distance between SNPs | 10 bp |
| SNP quality | 30 |
| Mapping/read quality | 25 |
| Z-score | 1.96 |

CSI Phylogeny performed SNP filtering and site validation, then generated a maximum-likelihood phylogenetic tree from the concatenated SNP alignment using FastTree 2. The Newick tree was visualized in iTOL v6. Metadata for sequence type, clonal complex, spa type, clinical/subclinical mastitis status and isolation location were added to the tree.

## 7. Antimicrobial-resistance gene identification

The presence of `mecA` and `mecC` was screened in all 41 genomes using SCCmecFinder v1.2. Antimicrobial-resistance genes were identified using the Resistance Gene Identifier (RGI) with default parameters against the Comprehensive Antibiotic Resistance Database (CARD).

## 8. Virulence-factor identification

Virulence-associated genes were identified using VFanalyzer from the Virulence Factor Database (VFDB). The resulting genes were grouped into adherence-related genes, enzyme-encoding genes, immune-evasion proteins, secretion-system genes and toxin-encoding genes.

## 9. Visualization and integrated interpretation

The SNP tree was visualized in iTOL v6 and annotated with isolate metadata. The pan-genome, cgMLST, AMR and virulence outputs were visualized in the figures reported in the article. The repository separates source tables, intermediate analysis outputs, editable visualization files and final figure exports.

## 10. Publication

Sivakumar, R., Pranav, P. S., Annamanedi, M., Chandrapriya, S., Isloor, S., Rajendhran, J., & Hegde, N. R. (2023). Genome sequencing and comparative genomic analysis of bovine mastitis-associated *Staphylococcus aureus* strains from India. *BMC Genomics*, 24, 44. https://doi.org/10.1186/s12864-022-09090-7
