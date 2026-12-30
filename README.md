# DNA Sequence Handling Using Python

## Objective
To read a DNA FASTA file using Python and calculate sequence length, nucleotide composition and GC content.

## Public Dataset
- Database: NCBI
- Organism: Homo sapiens
- Gene: INS (Insulin)
- Accession number: NM_000207.3
- Transcript length: 465 nucleotides

Source: https://www.ncbi.nlm.nih.gov/nuccore/NM_000207.3

## Methodology
1. Read the FASTA file using Python.
2. Extract the nucleotide sequence.
3. Calculate the sequence length.
4. Count adenine (A), thymine (T), guanine (G) and cytosine (C).
5. Calculate GC content.
6. Save the results in CSV format.

## Formula
GC content (%) = (G + C) / (A + T + G + C) × 100

## Results

| Parameter | Result |
|---|---:|
| Sequence length | 465 |
| Adenine (A) | 91 |
| Thymine (T) | 77 |
| Guanine (G) | 141 |
| Cytosine (C) | 156 |
| GC content | 63.87% |

## Project Files
- sequence_analysis.py: Python script
- sequence.fasta: Public nucleotide dataset
- output.csv: Sequence analysis results
- test.fasta: Example test sequences
- test_output.csv: Test results

## How to Run
Install Python 3 and run:

python sequence_analysis.py sequence.fasta

No additional Python libraries are required.

## Conclusion
The Python script successfully analyzes nucleotide sequences and calculates sequence length, nucleotide composition and GC content.
