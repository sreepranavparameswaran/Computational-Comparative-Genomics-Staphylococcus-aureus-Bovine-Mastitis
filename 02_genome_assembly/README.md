# SPAdes genome assembly: 41 bovine mastitis-associated *Staphylococcus aureus* isolates

This directory contains the paired-end SPAdes assembly workflow and per-isolate output structure for the 41 study genomes.

## Assembly method

The high-quality, adapter-free reads were assembled de novo using **SPAdes v3.11.1**. The batch runner accepts paired-end Illumina reads (`R1` and `R2`) and runs the standard SPAdes paired-end assembly command for each isolate. Adapter trimming is not performed by this workflow. Supply the adapter-free, quality-filtered FASTQ files produced by the upstream read-preprocessing step.

## 1. Complete the sample manifest

`metadata/sample_manifest.tsv` contains the 41 strain identifiers from the isolate metadata table. Fill in the `read1` and `read2` columns with the corresponding adapter-free FASTQ paths.

Paths may be absolute or relative to the main `Staphylococcus_aureus_Bovine_Mastitis_Comparative_Genomics/` project directory. Do not infer mappings from similar-looking names. Confirm each mapping against the original sample sheet or laboratory metadata before running the assembly.

Each row must contain the strain identifier and its matching R1 and R2 FASTQ paths, separated by tabs. Use the verified file names and paths for the actual samples.

## 2. Run SPAdes for all 41 isolates

From this directory, run:

```bash
python3 scripts/run_spades_batch.py \
  --threads 8 \
  --memory 32
```

Replace `8` and `32` with values appropriate for the machine running the assemblies. `--threads` is the number of CPU threads per isolate; `--memory` is the memory limit in GB per SPAdes process. Runs are sequential, so the limits apply to one isolate at a time.

The runner checks that SPAdes v3.11.1 is available, validates all manifest entries before starting, records the exact command and run metadata, and creates one output directory per strain. The default behavior is strict: it stops before assembly if any row is incomplete or any input file is missing.

To process only rows with both read files supplied while leaving incomplete rows pending, add `--skip-incomplete`:

```bash
python3 scripts/run_spades_batch.py \
  --threads 8 \
  --memory 32 \
  --skip-incomplete
```

If SPAdes is not on `PATH`, provide its executable explicitly:

```bash
python3 scripts/run_spades_batch.py \
  --spades-bin /path/to/spades.py \
  --threads 8 \
  --memory 32
```

A completed output directory is not overwritten. An existing incomplete output directory causes the runner to stop, preventing accidental loss of previous results. Review or move that directory before rerunning the sample.

## 3. Collect assembly statistics

After assemblies have completed, run:

```bash
python3 scripts/collect_assembly_stats.py
```

This writes `results/statistics/assembly_statistics.tsv` with the number of contigs, total assembly length, largest contig, N50, GC percentage, and ambiguous-base count calculated from each `contigs.fasta` file.
