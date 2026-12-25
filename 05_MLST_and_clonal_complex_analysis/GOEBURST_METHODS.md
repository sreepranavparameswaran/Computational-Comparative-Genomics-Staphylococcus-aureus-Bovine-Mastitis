# Methods: clonal-complex assignment using goeBURST in PHYLOViZ

The seven-locus MLST profiles obtained for the 41 *Staphylococcus aureus* isolates were used to infer relationships between sequence types (STs) and identify clonal complexes (CCs). The analysis was performed in PHYLOViZ v2.0, a Java-based platform for analysis and visualization of sequence-based typing data and associated isolate metadata [3, 4].

## Preparation and loading of the data

Two tab-delimited input files were prepared for PHYLOViZ:

1. **Typing Data (`goeBURST_analysis/inputs/typing_data.tsv`)**: contains one row for each distinct ST. The first column is the ST identifier, followed by the seven allele columns in the order `arcC`, `aroE`, `glpF`, `gmk`, `pta`, `tpi`, and `yqiL`.
2. **Isolate Data (`goeBURST_analysis/inputs/isolate_data.tsv`)**: contains one row per isolate, including its ST identifier and associated isolate metadata. The `ST` column is the linking key connecting each isolate record to its allele profile in the Typing Data file.

The data were loaded through **File → Load Dataset** in PHYLOViZ. The dataset type was specified as MLST. The Typing Data file was loaded first, followed by the Isolate Data file, with `ST` selected as the linking key. The repeated ST values in the Isolate Data file preserve the frequency of each sequence type across the 41 isolates. This follows the PHYLOViZ input-file requirements for typing profiles and ancillary isolate data [5].

## goeBURST analysis

After loading the dataset, the Typing Data item was selected and the **Compute → goeBURST** analysis was launched. The goeBURST algorithm uses eBURST distance and globally optimised link selection and tie-breaking rules to infer relationships between related STs and to identify groups of related sequence types [6]. The resulting goeBURST output displays the STs assigned to each group and the links inferred between them.

PHYLOViZ documentation describes the single-locus-variant (SLV) level as the usual default for MLST clonal-complex analysis; double-locus-variant (DLV) and triple-locus-variant (TLV) levels can also be selected [5].

## PHYLOViZ input and analysis documentation

- Download and installation: <https://phyloviz.readthedocs.io/en/latest/dowload_and_install.html>
- Loading data: <https://phyloviz.readthedocs.io/en/latest/loading_data.html>
- Data analysis and goeBURST: <https://phyloviz.readthedocs.io/en/latest/data_analysis.html>
