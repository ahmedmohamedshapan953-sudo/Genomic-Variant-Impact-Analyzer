from Bio.Seq import Seq

reference_dna = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
patient_dna   = Seq("ATGGCCATTGTAATGGGTCGCTGAAAGGGTGCCCGATTG")

# بنمشي خطوة بـ 3 حروف (كودون بكودون) بدل حرف بحرف!
for i in range(0, len(reference_dna), 3):
    ref_codon = reference_dna[i:i+3]
    pat_codon = patient_dna[i:i+3]
    
    if ref_codon != pat_codon:
        ref_aa = ref_codon.translate()
        pat_aa = pat_codon.translate()
        
        print(f"Mutation in Codon {(i//3) + 1} (Bases {i+1}-{i+3}):")
        print(f"  DNA: {ref_codon} ---> {pat_codon}")
        print(f"  Protein: {ref_aa} ---> {pat_aa}")
        
        if pat_aa == "*":
            print("  Impact: ⚠️ NONSENSE (Stop Codon!)")
        elif ref_aa != pat_aa:
            print("  Impact: ⚠️ MISSENSE (Amino Acid Changed!)")
        else:
            print("  Impact: ✅ SILENT (Same Amino Acid)")
        print("-" * 35)

