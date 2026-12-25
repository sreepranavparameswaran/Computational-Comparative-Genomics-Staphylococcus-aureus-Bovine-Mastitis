#!/usr/bin/env python3
"""Batch Prokka annotation for the isolate manifest."""
import argparse, csv, datetime, shutil, subprocess, sys
from pathlib import Path

SCRIPT_DIR=Path(__file__).resolve().parent
ROOT=SCRIPT_DIR.parent
MANIFEST=ROOT/"config"/"isolate_manifest.tsv"
LOGS=ROOT/"logs"
OUTPUTS={
    ".tsv":ROOT/"annotation_tables",
    ".gbk":ROOT/"genbank",
    ".gff":ROOT/"gff3",
    ".ffn":ROOT/"nucleotide_cds",
    ".faa":ROOT/"proteins",
}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--prokka",default="prokka")
    ap.add_argument("--cpus",type=int,default=8)
    a=ap.parse_args()
    if a.cpus<1: ap.error("--cpus must be >= 1")
    if not shutil.which(a.prokka): raise SystemExit(f"Prokka executable not found: {a.prokka}")
    version=subprocess.run([a.prokka,"--version"],text=True,stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT,check=True).stdout.strip()
    with MANIFEST.open(newline="") as fh: rows=list(csv.DictReader(fh,delimiter="\\t"))
    LOGS.mkdir(parents=True,exist_ok=True)
    record=LOGS/"prokka_run_manifest.tsv"
    new=not record.exists()
    stamp=datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    with record.open("a",newline="") as rf:
        w=csv.writer(rf,delimiter="\\t")
        if new: w.writerow(["timestamp","isolate_id","input_fasta","version","status","command","log"])
        for row in rows:
            sid=row["isolate_id"]
            fasta=(MANIFEST.parent/row["input_fasta"]).resolve()
            if not fasta.is_file() or fasta.stat().st_size==0:
                print(f"[SKIP] {sid}: missing/empty input {fasta}",file=sys.stderr)
                w.writerow([stamp,sid,str(fasta),version,"MISSING_INPUT","",""])
                continue
            prefix=sid.replace(".","_").replace("-","_")
            out=ROOT/"work"/sid
            log=LOGS/f"{sid}.prokka.log"
            cmd=[a.prokka,str(fasta),"--outdir",str(out),"--prefix",prefix,
                 "--locustag",prefix.upper(),"--kingdom","Bacteria",
                 "--genus","Staphylococcus","--species","aureus","--strain",sid,
                 "--gram","+","--cpus",str(a.cpus),"--force"]
            with log.open("w") as lf:
                lf.write(f"Timestamp: {stamp}\\nVersion: {version}\\nCommand: {' '.join(cmd)}\\n\\n")
                result=subprocess.run(cmd,stdout=lf,stderr=subprocess.STDOUT)
            status="SUCCESS" if result.returncode==0 else f"FAILED_{result.returncode}"
            if result.returncode==0:
                for ext,dest in OUTPUTS.items():
                    src=out/f"{prefix}{ext}"
                    if src.exists():
                        dest.mkdir(parents=True,exist_ok=True)
                        shutil.copy2(src,dest/src.name)
            w.writerow([stamp,sid,str(fasta),version,status," ".join(cmd),str(log)])
            print(f"[{status}] {sid}")
    print(f"Run manifest: {record}")

if __name__=="__main__": main()
