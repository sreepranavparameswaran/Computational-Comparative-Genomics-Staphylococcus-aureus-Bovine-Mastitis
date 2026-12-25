# Prokka re-annotation

Prokka provides command-line annotation of bacterial draft genomes.

## Environment

```bash
conda create -n prokka -c conda-forge -c bioconda prokka
conda activate prokka
prokka --version
```

## Batch execution

From `02_Prokka_reannotation/`:

```bash
bash scripts/run_prokka_batch.sh --cpus 8
```

The script validates the 41 input FASTA paths in `config/isolate_manifest.tsv`, annotates each isolate independently, records the Prokka version and command, and writes per-isolate logs.

## Output folders

- `annotation_tables/`: feature annotation TSV files.
- `genbank/`: GenBank `.gbk` files.
- `gff3/`: GFF annotation files.
- `nucleotide_cds/`: nucleotide CDS FASTA `.ffn` files.
- `proteins/`: protein FASTA `.faa` files.
- `work/<isolate>/`: complete native Prokka output.
- `logs/`: per-isolate logs and `prokka_run_manifest.tsv`.

The workflow uses `--force` for each isolate's working output directory. Preserve prior outputs before rerunning if they need to be retained.
