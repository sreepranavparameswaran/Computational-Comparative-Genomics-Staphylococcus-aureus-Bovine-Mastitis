#!/usr/bin/env python3
"""Build a concatenated, reference-coordinate SNP alignment from a filtered SNP TSV.

Expected columns: chrom, pos, ref, alt, followed by one genotype column per
sample. Genotypes must be one of 0/0, 0/1, 1/1, 0, 1, A/C/G/T or N.
Missing/ambiguous calls are represented as N.
"""
import argparse, csv
from collections import OrderedDict
from pathlib import Path

def base_for(value, ref, alt):
    v = value.strip().replace("|", "/")
    if v in {"0", "0/0"}: return ref
    if v in {"1", "1/1"}: return alt
    if v in {"0/1", "1/0", "./.", ".", ""}: return "N"
    v = v.upper()
    return v if len(v) == 1 and v in "ACGTN" else "N"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("filtered_snp_tsv")
    ap.add_argument("output_fasta")
    args=ap.parse_args()
    with open(args.filtered_snp_tsv, newline="") as f:
        reader=csv.DictReader(f, delimiter="\t")
        fields=reader.fieldnames or []
        fixed={"chrom","pos","ref","alt"}
        if not fixed.issubset(fields): raise SystemExit("Required columns: chrom, pos, ref, alt")
        samples=[x for x in fields if x not in fixed and x not in {"depth","relative_depth","snp_quality","mapping_quality","z_score"}]
        seqs=OrderedDict((s,[]) for s in samples)
        for row in reader:
            for sample in samples:
                seqs[sample].append(base_for(row[sample], row["ref"].upper(), row["alt"].upper()))
    with open(args.output_fasta,"w") as out:
        for sample, bases in seqs.items():
            out.write(f">{sample}\n")
            sequence="".join(bases)
            for i in range(0,len(sequence),80): out.write(sequence[i:i+80]+"\n")
    print(f"Wrote alignment with {len(seqs)} samples and {len(next(iter(seqs.values()), []))} SNP sites")

if __name__=="__main__": main()
