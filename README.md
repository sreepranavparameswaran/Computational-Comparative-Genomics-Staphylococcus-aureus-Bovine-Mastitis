# Genome Sequencing and Comparative Genomic Analysis of Bovine Mastitis-Associated *Staphylococcus aureus* from India

**Publication:** Sivakumar, R., Pranav, P. S., Annamanedi, M., Chandrapriya, S., Isloor, S., Rajendhran, J., & Hegde, N. R. (2023). *Genome sequencing and comparative genomic analysis of bovine mastitis-associated Staphylococcus aureus strains from India*. **BMC Genomics, 24**, 44. https://doi.org/10.1186/s12864-022-09090-7

This repository organizes the whole-genome sequencing, genome assembly and annotation, pan-genome analysis, molecular typing, phylogenomic analyses, antimicrobial-resistance profiling, and virulence-factor characterization reported in the study.

The published author-contribution statement credits Parameswaran Sree Pranav and Ramamoorthy Sivakumar with performing whole-genome sequencing and analysis.

## Study design at a glance

The project contains two analytically distinct datasets:

| Dataset | Size | Main purpose |
|---|---:|---|
| Bovine mastitis-associated *S. aureus* isolates sequenced in this study | 41 genomes | Assembly, annotation, pan-genome, MLST, clonal complexes, spa typing, SNP phylogeny, AMR and virulence analysis |
| Indian *S. aureus* genome collection | 198 genomes | Expanded population-level cgMLST analysis, including the 41 genomes from this study |

Keep the 41-genome study dataset separate from the larger 198-genome cgMLST dataset. The latter has its own metadata and cgMLST inputs and must not be treated as 198 newly sequenced study isolates.

## Major findings reported in the publication

- 41 bovine mastitis-associated isolates were sequenced using Illumina NextSeq 500; minimum mean sequence coverage was 100×.
- Draft assemblies contained 26–132 contigs, with a mean genome size of 2.7 Mbp and average GC content of 32.7%.
- Pan-genome: 4,360 gene families; 1,878 core, 215 soft-core, 717 shell, and 1,550 cloud genes. The pan-genome was interpreted as almost closed.
- In-silico MLST identified 15 sequence types and five clonal complexes. CC8 contained 21 isolates and CC97 contained 10.
- Sixteen spa types were identified; eight isolates were untypeable.
- Reference-based SNP phylogeny grouped the 41 isolates into six major clades.
- The expanded cgMLST analysis included 198 Indian *S. aureus* genomes, used a 1,861-locus scheme, and resolved 18 clades.
- Seventeen different AMR genes were identified among the 41 study genomes. SCCmecFinder screening classified all 41 isolates as methicillin-susceptible *S. aureus* (MSSA).
- A total of 108 virulence-associated genes were identified and assessed across five functional groupings.

## Repository navigation

| Directory | Scope |
|---|---|
| `00_publication_and_references/` | Published article, supplementary files and bibliographic references |
| `01_isolate_metadata_and_accessions/` | Metadata for the 41 study isolates and the published genome accession inventory |
| `02_genome_assembly/` | SPAdes draft genome assemblies, logs and assembly statistics |
| `03_genome_annotation/` | RAST annotation and Prokka re-annotation for comparative analysis |
| `04_pan_genome_analysis/` | Roary and BPGA pan-genome analyses |
| `05_MLST_and_clonal_complex_analysis/` | Allelic profiles, sequence types and goeBURST/CC analysis |
| `06_spa_typing/` | spa repeat profiles and spa type assignments |
| `07_SNP_based_phylogeny/` | CSI Phylogeny analysis of the 41 study genomes |
| `08_cgMLST_population_analysis/` | 1,861-locus cgMLST analysis of 198 Indian genomes |
| `09_antimicrobial_resistance_analysis/` | SCCmecFinder and CARD/RGI results |
| `10_virulence_factor_analysis/` | VFDB VFanalyzer results and virulome distribution |

## Data source and accessions

The 41 study genome assemblies are listed in [`01_isolate_metadata_and_accessions/genome_accession_inventory.tsv`](01_isolate_metadata_and_accessions/genome_accession_inventory.tsv). The article's Supplementary Table S1 contains salient features of the 41 genomes. The additional supplementary file is retained separately under `00_publication_and_references/supplementary_information/`.

The 198-genome cgMLST metadata should be organized independently using the second supplementary file and the corresponding cgMLST project records.

## Figure map

| Paper figure | Analysis |
|---|---|
| Fig. 1 | Pan-genome composition and gene-family accumulation |
| Fig. 2 | Genome-wide SNP-based maximum-likelihood phylogeny of 41 mastitis-associated isolates |
| Fig. 3 | cgMLST minimum spanning tree of 198 Indian *S. aureus* genomes |
| Fig. 4 | Isolation-source distribution and clonal-complex/sequence-type composition of the 198-genome collection |
| Fig. 5 | Presence/absence heatmap of 17 AMR genes across 41 isolates |
| Fig. 6 | Presence/absence heatmap of 108 virulence-associated genes across 41 isolates |

## Citation

Please cite the published article when using the study design, published findings, or the data and figures curated in this repository. See `CITATION.cff`.

## Availability of data and materials
Genome sequences used in this study are available in NCBI with the following accession numbers: JAHSUU000000000, JAHSUV000000000, JAHSUK000000000, JAHSUR000000000, JAHSUQ000000000, JAHSUJ000000000, JAHRIE000000000, JAHNVJ000000000, JAHNVI000000000, JAHNVH000000000, JAHNVG000000000, JAHNVE000000000, JAHNVF000000000, JAHNVA000000000, JAHNVC000000000, JAHNVD000000000, JAHNVB000000000, JAHNUY000000000, JAHNUZ000000000, JAHNUW000000000, JAHNUX000000000, JAHNUS000000000, JAHNUT000000000, JAHNUQ000000000, JAHMIQ000000000, JAHMIP000000000, JAHMIR000000000, JAHMIO000000000, JAHLZV000000000, JAHLZT000000000, JAHLZU000000000, JAHLZO000000000, JAHLZM000000000, JAHLZK000000000, JAHLZL000000000, JAHLZJ000000000, JAHLZI000000000, JAHLZS000000000, JAHLZR000000000, JAHLZQ000000000, JAHLZP000000000.
