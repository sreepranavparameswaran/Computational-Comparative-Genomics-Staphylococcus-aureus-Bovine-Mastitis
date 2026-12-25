# Read Preprocessing

## Published workflow

Illumina adapter sequences were trimmed using **Trimmomatic** [32]. The resulting high-quality reads were used for downstream genome assembly.

## Workflow

```
Illumina NextSeq 500 sequencing
              |
              v
        Raw FASTQ reads
              |
              v
     Trimmomatic read trimming
              |
              v
      High-quality FASTQ reads
              |
              v
       Draft genome assembly
```

# Sequencing and Sample Overview

## Study isolates

Whole-genome sequencing was performed on 41 bovine mastitis-associated *Staphylococcus aureus* strains curated at the Department of Microbiology, Karnataka Veterinary, Animal & Fisheries Sciences University, Bengaluru, and the National Institute of Animal Biotechnology, Hyderabad [31].

The collection represented the following characteristics:

| Characteristic | Number of isolates |
|---|---:|
| Cows | 34 |
| Buffaloes | 7 |
| Karnataka | 34 |
| Meghalaya | 3 |
| Telangana | 2 |
| Gujarat | 1 |
| Uttar Pradesh | 1 |
| Subclinical mastitis | 23 |
| Clinical mastitis | 4 |
| Disease severity unrecorded | 14 |
| Urban setting | 12 |
| Suburban/town setting | 14 |
| Village setting | 15 |
| Collection year not recorded | 11 |
| 2009 | 8 |
| 2010 | 2 |
| 2011 | 13 |
| 2013 | 7 |

## Genomic DNA extraction and sequencing

Genomic DNA was extracted from each strain using the DNeasy Blood & Tissue Kit (Qiagen), following the manufacturer's instructions. RNA-free genomic DNA was used for library preparation and sequencing on the Illumina NextSeq 500 platform.

The publication reports a minimum mean sequence coverage of 100× for each genome.

## Provenance

- Study size: 41 *S. aureus* isolates.
- Sequencing platform: Illumina NextSeq 500.
- DNA extraction kit: DNeasy Blood & Tissue Kit (Qiagen).
