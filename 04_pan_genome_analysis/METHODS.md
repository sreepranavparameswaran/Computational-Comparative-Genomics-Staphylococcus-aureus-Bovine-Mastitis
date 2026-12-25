# Methods: pan-genome analysis

## Genome annotation and Roary analysis

All 41 genome sequences were re-annotated using Prokka v1.14.6. The Prokka GFF3 files were used as inputs for pan-genome analysis with Roary v3.13.0. Roary was executed from the command line with the 41 GFF3 files supplied together in a single run.

The gene-family distribution is reported in four prevalence classes:

| Class | Prevalence across the 41 strains |
|---|---:|
| Core | 99–100% |
| Soft core | 95–<99% |
| Shell | 15–<95% |
| Cloud | <15% |

The command-line wrapper in `scripts/roary/run_roary.sh` uses Roary's documented default minimum BLASTP identity (95%) and core-gene prevalence threshold (99%). The thread count is supplied when launching the script. These settings are recorded in the run log and can be changed through environment variables if the analysis configuration requires it.

## BPGA analysis

BPGA v1.3 was used for complementary pan-genome analysis and its associated outputs. BPGA has an interactive command-line workflow with an input-preparation stage followed by default and advanced pan-genome analysis options.

BPGA v1.3 documentation specifies GenBank (`.gbk`/`.gbff`) and protein FASTA (`.faa`) as supported inputs. The scripts in `scripts/bpga/` prepare one GenBank or protein FASTA file per isolate and launch the BPGA executable from its `bin` directory. Choose the input format that matches the files used for the BPGA analysis.

## Pan-genome expansion model

The pan-genome expansion was evaluated using the power-law function:

\[
f(x) = a x^b
\]

where *x* is the number of genomes and *f(x)* is the number of gene families. The reported exponent was `b = 0.0817389`, and the study interpreted the pan-genome as almost closed. The coefficient *a* was not provided in the supplied results text and is therefore not recorded here.
