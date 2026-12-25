# SNP-based phylogenetic analysis of *Staphylococcus aureus*

This directory contains the documented CSI Phylogeny workflow, the SNP-tree outputs supplied for the 41 bovine mastitis-associated isolates, and the iTOL annotation resources.

## Workflow

1. Map the 41 isolate genome sequences against the *S. aureus* K5 reference genome (NZ_CP020656.1) using CSI Phylogeny v1.4.
2. Calculate mapped-position depth and call SNPs using the CSI Phylogeny workflow and its bundled BWA, BEDTools, and SAMtools components.
3. Apply the reported SNP filters: minimum depth 10×, minimum relative depth 10%, minimum distance between SNPs 10 bp, SNP quality 30, mapping quality 25, and Z-score 1.96.
4. Perform CSI Phylogeny site validation and infer the maximum-likelihood tree from the concatenated SNP alignment using FastTree 2.
5. Export the Newick tree and annotate it in iTOL v6 with ST, CC, spa type, mastitis status, and state.

## Running CSI Phylogeny

The official CSI Phylogeny container is used by `scripts/run_csi_phylogeny.sh`. First place the K5 reference FASTA at `data/reference/K5_reference.fasta` and the 41 genome FASTA files in `data/genomes/`. Then run:

```bash
bash scripts/run_csi_phylogeny.sh
```

Optional arguments are input directory, reference FASTA, and output directory:

```bash
bash scripts/run_csi_phylogeny.sh data/genomes data/reference/K5_reference.fasta results/csi_phylogeny/run_01
```

The container downloads automatically if not already present. Docker must be installed.

## Published result

The manuscript reports 2,293,099 variant positions and 84.4% reference coverage, with the 41 isolates resolving into six major clades. See `RESULTS.md` for the clade summary and points requiring reconciliation against the supplied tree and metadata.
