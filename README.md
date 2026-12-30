# DNA Sequence Handling Using Python

## Objective
Parse DNA FASTA files and report sequence length, A/T/G/C counts and GC content in CSV.

## Public dataset
Selected record: Homo sapiens BRCA1 transcript variant 1, RefSeq NM_007294.4.
Source: https://www.ncbi.nlm.nih.gov/nuccore/NM_007294.4
Download the FASTA and save it as sequence.fasta. This is an mRNA transcript represented using DNA letters, not genomic DNA.

## Files
- sequence_analysis.py: Python script
- test.fasta: Two synthetic sequences
- test_output.csv: Generated test results
- sequence.fasta: Public dataset (download separately)
- output.csv: Public dataset results (generate after download)

## Run
Python 3 required. No external libraries.
```
python sequence_analysis.py sequence.fasta
```
On Windows use py instead of python if necessary.

Test:
```
python sequence_analysis.py test.fasta -o test_output.csv
```

## Method
The script reads FASTA headers and joins sequence lines. It counts A, T, G and C, and groups valid ambiguous DNA letters under Other. GC% = (G+C)/(A+T+G+C) x 100. Ambiguous bases are excluded from the denominator. GC is blank if no known bases exist. Multiple records are supported.

## Test results
Both synthetic records have GC content 50%. These are not public dataset results.
