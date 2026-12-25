# BPGA Pan-Genome Analysis

This directory contains the BPGA v1.3 analysis workspace and the files generated or used during the pan-genome analysis of 41 *Staphylococcus aureus* isolates associated with bovine mastitis in India.

BPGA (Bacterial Pan Genome Analysis) was used alongside Roary for pan-genome characterization. The workspace contains pan-genome and core-genome data, sequence files, clustering information, functional annotation summaries, phylogenetic outputs, plots, and supporting files.

## Directory contents

The original BPGA workspace contains the executable `BPGA-Version-1.3.exe`, supporting executables and runtime files, sequence and clustering data, functional annotation outputs, plotting files, and generated reports. The original filenames and directory organization should be retained when archiving the analysis.

### Main data and sequence files

| File | Description |
|---|---|
| `INPUT_all.faa` | Protein FASTA input file present in the BPGA workspace. |
| `pan.fasta` | Pan-genome representative sequence file. |
| `core_concat.fasta` | Concatenated core-genome sequence file. |
| `pan_genome.txt` | Pan-genome data file. |
| `core_genome.txt`, `core.txt`, `core_seq.txt` | Core-genome data and sequence-related files. |
| `accessory_seq.txt`, `unique_seq.txt` | Accessory- and unique-gene sequence data. |
| `matrix.txt` | Gene presence/absence matrix. |
| `curve.xls`, `fit.log` | Pan-genome/core-genome curve and fitting-related files. |
| `3.ctrl_G2.txt`, `3.ctrl_G2_seq.txt`, `4.cluster_with_genome.txt` | Control, sequence, and clustering-related files. |

### Functional annotation files

The workspace contains COG- and KEGG-related outputs, including:

- `Cog_Category1.txt` and `Major_Cog_Category1.txt`
- `CORE_COG_hits3.txt`, `ACCESSORY_COG_hits.txt`, `UNIQUE_COG_hits.txt`, and related files
- `CORE_kegg_hits.txt`, `ACCESSORY_kegg_hits.txt`, `UNIQUE_kegg_hits.txt`, and related files
- `Kegg_count_details1.txt`
- `kegg_core_id.txt`, `kegg_accessory_id.txt`, and `kegg_unique_id.txt`
- `cog.udb`, `kegg.udb`, and associated reference files

These files support functional classification and pathway-related analyses represented in the BPGA workspace.

### Phylogenetic and visualization outputs

The workspace includes:

- `CORE_PHYLOGENY.ph` and `CORE_PHYLOGENY_MOD.ph`
- `PAN_PHYLOGENY.ph`, `PAN_PHYLOGENY_MOD.ph`, and `PAN_PHYLOGENY_MOD.nwk`
- `Core_phylogeny.pdf` and `Pan_phylogeny.pdf`
- `Core_Pan_Plot.pdf` and `Core_Pan_Dot_Plot.pdf`
- `COG_DISTRIBUTION.pdf` and `COG_DISTRIBUTION_DETAILS.pdf`
- `KEGG_DISTRIBUTION.pdf` and `KEGG_DISTRIBUTION_DETAILS.pdf`
- `Results/Default_Core_Pan_Plot.pdf`, `Results/Histogram.pdf`, and `Results/New_Genes_Plot.pdf`

The `.plt` files contain plotting-related files used by the BPGA workspace.

### Supporting directories

| Directory | Contents |
|---|---|
| `Results/` | BPGA result plots and the `stats.xls` workbook. |
| `Supporting_files/` | Supporting data for default core/pan plots, histograms, new-gene counts, and clustering. |
| `Sequences/` | Sequence-related workspace directory. |
| `cpfworkrt/` | Runtime support files distributed with the BPGA workspace. |

## Pan-genome results reported in the study

The pan-genome analysis of 41 *S. aureus* isolates identified **4,360 gene families** in total.

| Gene category | Occurrence among strains | Gene families |
|---|---:|---:|
| Core | 99–100% | 1,878 |
| Soft core | 95–<99% | 215 |
| Shell | 15–<95% | 717 |
| Cloud | 0–<15% | 1,550 |
| **Total** | **0–100%** | **4,360** |

The reported power-law expansion parameter was **b = 0.0817389**. The study interpreted this value and the gene-family accumulation curve as indicating an almost-closed pan-genome for the sampled bovine mastitis-associated *S. aureus* population.

These summary values are the results reported in the study; consult the relevant BPGA output files when tracing a particular calculation or plot.

## Software and workflow

- **Software:** BPGA v1.3
- **Analysis:** Pan-genome characterization, including core, accessory, and unique gene components, functional classification, and phylogenetic outputs.
- **Related workflow:** Prokka-annotated genome files were also used for the Roary pan-genome analysis in the associated project.

The `.exe` files are Windows executables and may require a compatible Windows environment or runtime. Their presence does not imply that they can run natively on Linux.

## Citation

Chaudhari NM, Gupta VK, Dutta C. 2016. BPGA- an ultra-fast pan-genome analysis pipeline. *Scientific Reports* 6:24373. https://doi.org/10.1038/srep24373
