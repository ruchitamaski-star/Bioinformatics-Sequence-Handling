import csv, argparse
from pathlib import Path
def records(path):
    h=None; parts=[]
    with open(path,encoding="utf-8-sig") as f:
        for line in f:
            line=line.strip()
            if not line: continue
            if line.startswith(">"):
                if h is not None: yield h,"".join(parts)
                h=line[1:].strip(); parts=[]
                if not h: raise ValueError("Empty header")
            elif h is None: raise ValueError("Missing FASTA header")
            else: parts.append(line.upper())
    if h is not None: yield h,"".join(parts)
def analyze(seq):
    if not seq or set(seq)-set("ACGTNRYSWKMBDHV"): raise ValueError("Invalid or empty DNA sequence")
    a,t,g,c=[seq.count(x) for x in "ATGC"]
    n=a+t+g+c
    return [len(seq),a,t,g,c,len(seq)-n,round(100*(g+c)/n,2) if n else None]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("fasta",type=Path)
    ap.add_argument("-o","--output",type=Path,default=Path("output.csv"))
    args=ap.parse_args()
    rows=[(h,*analyze(seq)) for h,seq in records(args.fasta)]
    if not rows: raise ValueError("No FASTA records")
    with args.output.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["Sequence ID","Length","A","T","G","C","Other","GC Content (%)"]); w.writerows(rows)
    for row in rows: print(row)
    print("Saved",args.output)
if __name__=="__main__": main()
