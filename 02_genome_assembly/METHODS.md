# Genome assembly methods

Forty-one bovine mastitis-associated *Staphylococcus aureus* isolates were included in the study. Adapter sequences were removed during read preprocessing, and high-quality adapter-free reads were assembled de novo using SPAdes v3.11.1.

The batch workflow in this directory uses paired-end FASTQ inputs and the standard SPAdes paired-end interface (`-1` and `-2`). Thread and memory limits are specified at run time and recorded in `results/run_records.tsv`. No additional assembly mode or optional correction flag is applied by the runner.

The final assembly outputs are retained separately for each isolate under `results/assemblies/<sample_id>/`. Assembly statistics are calculated from `contigs.fasta` and written to `results/statistics/assembly_statistics.tsv`.

For the published study, draft assemblies contained 26–132 contigs. The reported mean genome size was 2.7 Mbp and average GC content was 32.7%.
