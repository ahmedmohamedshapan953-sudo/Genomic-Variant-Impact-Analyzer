# 🧬 Genomic Variant Impact Analyzer

A lightweight Python bioinformatics tool designed to compare a patient's DNA sequence against a reference gene sequence (`FASTA` format), identify point mutations codon-by-codon, and classify their clinical impact on the resulting protein.

## 🚀 Features
- **Automated Variant Detection:** Compares reference and patient sequences accurately.
- **Clinical Classification:** Categorizes mutations into **Missense**, **Nonsense (Premature Stop)**, or **Silent**.
- **Research-Ready Output:** Exports all detected variants into a clean `.csv` report using `Pandas`.

## 🛠️ Tech Stack
- **Python 3**
- **Biopython** (`SeqIO`, `Seq`)
- **Pandas**
