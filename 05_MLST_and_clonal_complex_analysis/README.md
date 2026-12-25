# MLST and clonal-complex analysis

This directory contains the in silico MLST records for 41 *Staphylococcus aureus* isolates, the seven-locus profiles prepared for PHYLOViZ, goeBURST analysis documentation, and supporting result tables.

## Workflow

1. **In silico MLST:** whole-genome sequences were analysed using the MLST 2.0 web server of the Center for Genomic Epidemiology. Per-isolate result files are kept in `mlst_profiles/`.
2. **Profile consolidation:** the seven allele identifiers (`arcC`, `aroE`, `glpF`, `gmk`, `pta`, `tpi`, and `yqiL`) were consolidated into an isolate-level table in `source_data/mlst_profiles_by_isolate.tsv`.
3. **PHYLOViZ input preparation:** `scripts/prepare_phyloviz_inputs.py` validates the isolate-level profiles and writes the two tab-delimited files required by PHYLOViZ: `typing_data.tsv` and `isolate_data.tsv`.
4. **goeBURST:** load the two files into PHYLOViZ v2.0 as an MLST dataset and run the goeBURST algorithm from the Typing Data menu. The graphical analysis itself is performed in the PHYLOViZ application, not by the Python scripts in this directory.
5. **Result summaries and audit:** `scripts/summarize_mlst_cc.py` generates ST and CC summaries and compares the uploaded `CCs.xlsx` assignments with the CC labels in the study isolate metadata workbook.

# References

1. Larsen MV, Cosentino S, Rasmussen S, Friis C, Hasman H, Marvig RL, Jelsbak L, Sicheritz-Pontén T, Ussery DW, Aarestrup FM, Lund O. 2012. Multilocus sequence typing of total-genome-sequenced bacteria. *Journal of Clinical Microbiology* 50(4):1355–1361. https://doi.org/10.1128/JCM.06094-11

2. Jolley KA, Bray JE, Maiden MCJ. 2018. Open-access bacterial population genomics: BIGSdb software, the PubMLST.org website and their applications. *Wellcome Open Research* 3:124. https://doi.org/10.12688/wellcomeopenres.14826.1

3. Francisco AP, Vaz C, Monteiro PT, Melo-Cristino J, Ramirez M, Carriço JA. 2012. PHYLOViZ: phylogenetic inference and data visualization for sequence based typing methods. *BMC Bioinformatics* 13:87. https://doi.org/10.1186/1471-2105-13-87

4. Nascimento M, Sousa A, Ramirez M, Francisco AP, Carriço JA, Vaz C. 2017. PHYLOViZ 2.0: providing scalable data integration and visualization for multiple phylogenetic inference methods. *Bioinformatics* 33(1):128–129. https://doi.org/10.1093/bioinformatics/btw582

5. PHYLOViZ 2.0 documentation. Loading data and Data analysis.  
   https://phyloviz.readthedocs.io/en/latest/loading_data.html  
   https://phyloviz.readthedocs.io/en/latest/data_analysis.html

6. Francisco AP, Bugalho M, Ramirez M, Carriço JA. 2009. Global optimal eBURST analysis of multilocus typing data using a graphic matroid approach. *BMC Bioinformatics* 10:152. https://doi.org/10.1186/1471-2105-10-152

## Software and database resources

- Center for Genomic Epidemiology MLST service: https://cge.cbs.dtu.dk/services/MLST/
- PubMLST: https://pubmlst.org/
- PHYLOViZ: https://www.phyloviz.net/
- PHYLOViZ installation documentation: https://phyloviz.readthedocs.io/en/latest/dowload_and_install.html
