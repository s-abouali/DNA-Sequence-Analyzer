def is_valid_dna(sequence):
    return all(base in "ATCG" for base in sequence)


def nucleotide_count(sequence):
    return {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "C": sequence.count("C"),
        "G": sequence.count("G")
    }


def gc_content(sequence):
    gc = sequence.count("G") + sequence.count("C")
    return (gc / len(sequence)) * 100


def reverse_complement(sequence):
    complement = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }

    reverse = sequence[::-1]
    return "".join(complement[base] for base in reverse)


def find_motif(sequence, motif):
    positions = []

    for i in range(len(sequence) - len(motif) + 1):
        if sequence[i:i + len(motif)] == motif:
            positions.append(i + 1)

    return positions


def longest_repeat(sequence):
    longest = ""

    for length in range(len(sequence), 1, -1):
        seen = {}

        for i in range(len(sequence) - length + 1):
            part = sequence[i:i + length]

            if part in seen:
                return part

            seen[part] = True

    return longest


print("=" * 45)
print("        DNA SEQUENCE ANALYZER")
print("=" * 45)

dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

if not is_valid_dna(dna):
    print("\nInvalid DNA sequence!")
    print("Only A, T, C, and G are allowed.")
    exit()

counts = nucleotide_count(dna)

print("\nSequence Length:", len(dna))

print("\nNucleotide Counts")
for base, amount in counts.items():
    print(f"{base}: {amount}")

print(f"\nGC Content: {gc_content(dna):.2f}%")

print("\nReverse Complement:")
print(reverse_complement(dna))

motif = input("\nEnter a motif to search for: ").upper()

if motif:
    locations = find_motif(dna, motif)

    if locations:
        print("Motif found at positions:", ", ".join(map(str, locations)))
    else:
        print("Motif not found.")

repeat = longest_repeat(dna)

if repeat:
    print("\nLongest Repeated Sequence:")
    print(repeat)
else:
    print("\nNo repeated sequences found.")