# Methods: SNP identification and phylogenetic reconstruction

## Reference-based SNP identification

Genome-wide SNP-based phylogenetic analysis of the 41 *Staphylococcus aureus* isolates was performed using CSI Phylogeny v1.4. The *S. aureus* K5 genome (NCBI accession NZ_CP020656.1) was used as the reference genome. The isolate genome sequences were mapped against the reference using the BWA component of CSI Phylogeny. The depth of mapped positions was calculated using `genomeCoverageBed` from BEDTools v2.16.2, and SNP calling was performed using the `mpileup` component of SAMtools v0.1.18.

SNPs were retained using the following criteria: minimum depth of 10× at SNP positions, minimum relative depth of 10% at SNP positions, minimum distance of 10 bp between SNPs, minimum SNP quality of 30, minimum read-mapping quality of 25, and a minimum Z-score of 1.96. CSI Phylogeny performs SNP filtering and site validation before constructing the concatenated SNP alignment.

## Phylogenetic tree construction

A maximum-likelihood phylogenetic tree was inferred from the concatenated SNP alignment using FastTree 2 within the CSI Phylogeny workflow. The resulting Newick tree was visualized using the iTOL v6 online platform. The tree was annotated manually with isolate sequence type (ST), clonal complex (CC), spa type, clinical or subclinical mastitis status, and state of isolation.

## Parameters

| Parameter | Value |
|---|---:|
| Minimum SNP depth | 10× |
| Minimum relative SNP depth | 10% |
| Minimum distance between SNPs | 10 bp |
| Minimum SNP quality | 30 |
| Minimum read-mapping quality | 25 |
| Minimum Z-score | 1.96 |

## References
## Software and resources

- CSI Phylogeny v1.4: https://cge.food.dtu.dk/services/CSIPhylogeny/
- CSI Phylogeny Docker image and command-line documentation: https://hub.docker.com/r/genomicepidemiology/csiphylogeny
- BWA: Li H, Durbin R. (2009). Fast and accurate short read alignment with Burrows-Wheeler transform. *Bioinformatics* 25(14):1754–1760. https://doi.org/10.1093/bioinformatics/btp324
- BEDTools: Quinlan AR, Hall IM. (2010). BEDTools: a flexible suite of utilities for comparing genomic features. *Bioinformatics* 26(6):841–842. https://doi.org/10.1093/bioinformatics/btq033
- SAMtools: Li H, et al. (2009). The Sequence Alignment/Map format and SAMtools. *Bioinformatics* 25(16):2078–2079. https://doi.org/10.1093/bioinformatics/btp352
- FastTree 2: Price MN, Dehal PS, Arkin AP. (2010). FastTree 2 – approximately maximum-likelihood trees for large alignments. *PLoS ONE* 5(3):e9490. https://doi.org/10.1371/journal.pone.0009490
- iTOL: Letunic I, Bork P. (2021). Interactive Tree Of Life (iTOL) v5: an online tool for phylogenetic tree display and annotation. *Nucleic Acids Research* 49(W1):W293–W296. https://doi.org/10.1093/nar/gkab301
