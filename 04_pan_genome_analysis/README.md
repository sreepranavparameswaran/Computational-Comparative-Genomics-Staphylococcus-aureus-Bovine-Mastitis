# Pan-genome analysis of bovine mastitis-associated *Staphylococcus aureus*

This directory contains the pan-genome analysis documentation, reported summary data, figure assets, and workflow scripts for the 41 *S. aureus* isolates from India (18 clinical and 23 subclinical mastitis-associated isolates).

## Study summary

| Metric | Result |
|---|---:|
| Genomes analysed | 41 |
| Total gene families reported | 4,360 |
| Core gene families (99–100% of strains) | 1,878 |
| Soft-core gene families (95–<99%) | 215 |
| Shell gene families (15–<95%) | 717 |
| Cloud gene families (<15%) | 1,550 |
| Pan-genome expansion exponent, *b* | 0.0817389 |

The power-law regression was reported as `f(x) = a × x^b`, with `b = 0.0817389`. The manuscript interpreted the pan-genome as almost closed.

## Figure

**Figure 1. Pan-genome of 18 clinical and 23 subclinical mastitis-associated *S. aureus* isolates obtained from India.** Panel A shows the distribution of core, soft-core, shell, and cloud gene families. Panel B shows the pan-genome and core-genome gene-family accumulation curves.

![Original pan-genome figure](figures/Figure_1_original.webp)

The data-driven composition graphic is available at [`figures/pan_genome_composition.svg`](figures/pan_genome_composition.svg). Its values are taken from the reported category counts in Panel A. The original Panel B curve is preserved in the source figure; its underlying point-wise data were not supplied, so no synthetic curve points are generated here.

## Analysis workflow

```Prokka annotation
       |
       v
Prokka GFF3 files
       |
       v
     Roary
       |
       v
Gene presence/absence and pan-genome analysis

BPGA analysis
       |
       v
Core, accessory and unique genome analysis
       |
       v
Functional and phylogenetic outputs
```

### Roary

Roary is run from the command line using all 41 Prokka GFF3 files:

```bash
bash scripts/roary/run_roary.sh /path/to/prokka_gff3 /path/to/roary_output 8
```

The script checks that 41 GFF/GFF3 files are available, records the input manifest and run log, and then summarizes `gene_presence_absence.csv` into gene-family categories.

### BPGA

BPGA v1.3 has its own input-preparation stage and interactive command-line interface. The BPGA documentation lists GenBank (`.gbk`/`.gbff`) and protein FASTA (`.faa`) as supported input types. The BPGA input-preparation script stages one file per isolate:

```bash
python3 scripts/bpga/prepare_bpga_inputs.py --format gbff
```

Alternatively, stage protein FASTA files:

```bash
python3 scripts/bpga/prepare_bpga_inputs.py --format faa
```

Launch BPGA from its `bin` directory (the path is installation-specific):

```bash
bash scripts/bpga/run_bpga.sh /path/to/BPGA/bin
``


