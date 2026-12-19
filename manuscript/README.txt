Where Rakić's transitivity criterion for the g-plus relation fails over rings
Haobo Ma and Wenlin Zhang, 19 December 2026. CC BY 4.0.

Build the paper from this directory with Tectonic 0.17.0
    tectonic note.tex
Alternatively, run pdflatex note.tex twice. The bibliography is inline.

With Python 3.9 or later and the standard library, run
    python3 check.py
    python3 increments.py

The first program enumerates the six upper triangular entries in row order
over F_2. It multiplies all pairs, computes both principal ideals, tests the
selection identities and the sandwich equation, and enumerates triples and
minus witnesses. There are 64 elements, 8 units, 11 supported elements,
96 comparisons and 145 chains among 262144 triples. There are zero failures
of transitivity and zero minus witnesses for a below c.

The second program repeats the first check, then compares the two additive
spans of Lemma 2 for all 153 reflexive pairs (b,v) in this ring. It uses
binary vector addition to generate both spans from the definitions.

The linked Lean declaration in the paper proves the binary counterexample.
The general ring, finite-choice, matrix and operator results have written
proofs in the paper.
