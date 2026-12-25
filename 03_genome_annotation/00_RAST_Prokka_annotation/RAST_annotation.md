# RAST genome annotation

RAST (Rapid Annotations using Subsystems Technology) is available as a web-based genome annotation service. Draft genome FASTA files can be submitted through the RAST Server, processed remotely, reviewed and exported.

**RAST Server:** https://rast.nmpdr.org/

## Per-isolate workflow

For each of the 41 *Staphylococcus aureus* assemblies:

1. Sign in to the RAST Server.
2. Submit the isolate's draft genome FASTA file from `../fna_files_41_isolates/`.
3. Use the corresponding isolate identifier as the genome name and select bacterial taxonomy.
4. Submit the annotation job.
5. Record the actual submission/job identifier and status in `records/rast_submission_log.tsv`.
6. Export the completed annotation and record the exported filenames and date.

## Command-line route

A command-line client is available through the BV-BRC/PATRIC `p3-rast.pl` utility. Its documentation states that it submits a FASTA file to the RAST service, waits for the remote job, and formats the returned result. This is command-line access to a remote RAST service, not a locally running RAST annotation engine.

- `p3-rast` command reference: https://p3.theseed.org/p3_docs/cli_tutorial/command_list/p3-rast.html
- RASTtk getting started: https://www.bv-brc.org/docs/cli_tutorial/rasttk_getting_started.html

The web interface is the direct RAST Server route. CLI availability and authentication depend on the current BV-BRC/PATRIC account and software environment.

## References

1. Aziz RK, et al. The RAST Server: rapid annotations using subsystems technology. *BMC Genomics*. 2008;9:75. https://doi.org/10.1186/1471-2164-9-75
2. Overbeek R, et al. The SEED and the rapid annotation of microbial genomes using subsystems technology (RAST). *Nucleic Acids Research*. 2014;42:D206-D214. https://doi.org/10.1093/nar/gkt1226
3. BV-BRC. RASTtk: Getting Started With The Default Pipeline. https://www.bv-brc.org/docs/cli_tutorial/rasttk_getting_started.html
