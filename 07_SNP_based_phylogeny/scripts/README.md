# SNP phylogeny scripts

## Tool-specific scripts

| Script | Tool | Function |
|---|---|---|
| `00_check_software_versions.sh` | BWA, BEDTools, SAMtools, FastTree | Reports installed tool versions |
| `01_index_reference_bwa.sh` | BWA | Builds the K5 reference index |
| `02_map_reads_bwa.sh` | BWA + SAMtools | Maps paired-end reads, sorts/indexes BAMs, records flagstat |
| `02b_map_assembled_genomes_bwa.sh` | BWA + SAMtools | Maps assembled genome FASTA files, sorts/indexes BAMs |
| `03_coverage_bedtools.sh` | BEDTools | Generates per-position depth and coverage histograms |
| `04_call_snps_samtools.sh` | SAMtools | Generates a multi-sample mpileup file |
| `05_filter_snp_sites.py` | Python | Applies reported thresholds to a parsed SNP-candidate TSV |
| `06_build_snp_alignment.py` | Python | Builds a concatenated SNP alignment from filtered genotype calls |
| `07_infer_tree_fasttree.sh` | FastTree 2 | Infers a nucleotide maximum-likelihood tree |
| `08_run_modular_workflow.sh` | All preceding stages | Runs reference indexing, mapping, coverage and mpileup stages |

## Execution

Check versions:

```bash
bash scripts/00_check_software_versions.sh
```

For paired-end reads:

```bash
bash scripts/08_run_modular_workflow.sh
```

For assembled genome FASTA inputs, first run BWA indexing, then:

```bash
bash scripts/01_index_reference_bwa.sh
bash scripts/02b_map_assembled_genomes_bwa.sh
bash scripts/03_coverage_bedtools.sh
bash scripts/04_call_snps_samtools.sh
```

After SNP calls have been parsed and validated into the documented candidate-table schema, run:

```bash
python3 scripts/05_filter_snp_sites.py candidates.tsv filtered_snps.tsv
python3 scripts/06_build_snp_alignment.py filtered_snps.tsv results/csi_phylogeny/snp_alignment.fasta
bash scripts/07_infer_tree_fasttree.sh results/csi_phylogeny/snp_alignment.fasta results/tree/snp_tree.nwk
```
