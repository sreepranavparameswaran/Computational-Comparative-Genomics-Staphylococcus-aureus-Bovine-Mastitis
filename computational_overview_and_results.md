# Computational Overview and Results

## 1. Project overview

This project used whole-genome sequencing and comparative genomics to investigate the genetic diversity, population structure, antimicrobial-resistance repertoire and virulence-associated gene content of bovine mastitis-associated *Staphylococcus aureus* isolates from India. Two datasets were analysed: 41 bovine mastitis-associated genomes sequenced in the study and a wider collection of 198 Indian *S. aureus* genomes used for cgMLST population comparison.

## 2. Sequencing, assembly and annotation

The 41 study isolates were sequenced using Illumina NextSeq 500. Trimmomatic was used for adapter processing, SPAdes v3.11.1 for de novo assembly, and the RAST server for initial genome annotation. The genomes had a minimum mean sequencing coverage of 100×. Draft assemblies ranged from 26 to 132 contigs, with an average genome size of 2.7 Mbp and average GC content of 32.7%.

All genomes were subsequently re-annotated using Prokka v1.14.6 to produce GFF3 files for pan-genome analysis.

## 3. Pan-genome analysis

The pan-genome of the 41 study isolates contained **4,360 gene families**:

| Gene category | Number of genes |
|---|---:|
| Core | 1,878 |
| Soft core | 215 |
| Shell | 717 |
| Cloud | 1,550 |
| **Total** | **4,360** |

The core category was defined as genes present in more than 99% of the strains. The article reported a power-law expansion parameter of **b = 0.0817389**, supporting the interpretation that the pan-genome was almost closed.

## 4. MLST and clonal-complex analysis

In-silico MLST assigned the 41 genomes to **15 sequence types (STs)** and five clonal complexes (CCs).

- CC8 was the largest complex, comprising 21 isolates.
- CC97 was the second largest, comprising 10 isolates.
- The other assigned complexes were CC1, CC5 and CC30.
- ST672, ST580 and ST4976 were not assigned to a known clonal complex in the reported analysis.

The most frequently represented sequence types included ST2454 (17 isolates), ST2459 (five isolates) and ST4968 (four isolates).

## 5. spa typing

Sixteen different spa types were identified among the 41 genomes, while eight isolates were untypeable. The article found no overall association between clinical/subclinical mastitis status or Indian state of isolation and the typing assignments.

## 6. Genome-wide SNP phylogeny

CSI Phylogeny v1.4 was used to perform reference-based SNP analysis against *S. aureus* strain K5 (NZ_CP020656.1). The publication reported **2,293,099 variant positions** with 84.4% coverage. The maximum-likelihood phylogeny differentiated the 41 isolates into **six major clades**.

The largest clade contained 17 ST2454/CC8 isolates. The second-largest clade contained 14 isolates and was divided into subclades VIA and VIB; the latter included 10 isolates belonging to CC97-associated sequence types.

## 7. cgMLST analysis of 198 Indian genomes

The wider population analysis included **198 Indian *S. aureus* genomes**, including the 41 bovine mastitis-associated genomes from this study. The dataset contained 64 mastitis-associated genomes and 122 human clinical isolates, with the remaining genomes originating from dogs, fish, shrimp, water and soil.

The 1,861-locus cgMLST analysis assigned 40 sequence types and six clonal complexes and resolved 18 clades in the minimum spanning tree. The MST highlighted *S. aureus* MUF256, a human wound isolate from Karnataka, as the central/rooted reference in the reported tree.

The analysis showed that CC97 formed a distinct group composed entirely of mastitis-associated isolates in the Indian genome collection. CC8 included both bovine- and human-associated genomes in parts of the population structure.

## 8. Antimicrobial-resistance analysis

RGI analysis against CARD identified **17 different AMR genes** among the 41 study genomes. Four genes (`arlR`, `mepR`, `norA` and `mgrA`) were reported in all genomes, and `lmrS` was present in all except one strain. The study also identified lineage- or isolate-associated distributions for genes including `fosB`, `arlS`, `dfrG`, `blaZ`, `gyrA`, `parC`, `mepA`, `tet(K)`, `TEM-116` and `TEM-181`.

SCCmecFinder screening found no `mecA` or `mecC` in the 41 study genomes, which were classified as methicillin-susceptible *S. aureus* (MSSA).

## 9. Virulence-factor analysis

VFanalyzer/VFDB identified **108 virulence-associated genes** across the 41 genomes. The genes were grouped into five broad categories:

1. Adherence-related genes.
2. Enzyme-encoding genes.
3. Immune-evasion proteins.
4. Secretion-system genes.
5. Toxin-encoding genes.

Adhesion and biofilm-associated genes such as `ebp`, `efb`, `icaA`, `icaB` and `icaD` were widespread. The analysis also identified genes related to proteases, lipases, immune evasion, type VII secretion, hemolysins, enterotoxins and leukocidins. Several toxin-associated genes were restricted to particular isolates or lineages.

## 10. Integrated interpretation

The study revealed substantial genomic diversity among Indian bovine mastitis-associated *S. aureus* isolates, with CC8 and CC97 forming the major lineages in the 41-isolate dataset. The wider cgMLST comparison placed these lineages in the context of human- and animal-associated *S. aureus* genomes reported from India. AMR genes were distributed across the isolates, whereas some virulence-associated genes showed lineage-specific patterns.

## 11. Main publication figures

| Figure | Main content |
|---|---|
| Fig. 1 | Core, soft-core, shell and cloud genome composition and pan/core gene-family accumulation |
| Fig. 2 | SNP-based maximum-likelihood tree of the 41 mastitis-associated isolates |
| Fig. 3 | 1,861-locus cgMLST minimum spanning tree for 198 Indian genomes |
| Fig. 4 | Isolation-source distribution and CC/ST composition among the 198 genomes |
| Fig. 5 | Presence/absence heatmap of 17 AMR genes across 41 genomes |
| Fig. 6 | Presence/absence heatmap of 108 virulence-associated genes across 41 genomes |

## 12. Primary publication

Sivakumar, R., Pranav, P. S., Annamanedi, M., Chandrapriya, S., Isloor, S., Rajendhran, J., & Hegde, N. R. (2023). Genome sequencing and comparative genomic analysis of bovine mastitis-associated *Staphylococcus aureus* strains from India. *BMC Genomics*, 24, 44. https://doi.org/10.1186/s12864-022-09090-7
