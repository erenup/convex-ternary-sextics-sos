# Verification

The main theorem is proved in `paper/main.tex`, Sections 2--5. The explicit net and the refutation of the transverse conclusion of Blekherman's Conjecture 7.3 are in Section 6. The public plain-text proof records are under `verification/core/proofs/`.

The following claims rest on exact computation:

- the algebraic identities and worked example for the convex-sextic theorem;
- the rank certificate for the dense family of nets;
- the no-common-zero, residue-form, Jacobian-sign, and rank-one calculations for the explicit net;
- the multiplicity-four and five-simple-point structure of the six rank-one pencils;
- all listed negative controls.

The following claims are proved in the paper rather than by finite computation: the extreme-ray reduction, the Eisenbud--Levine--Khimshiashvili degree formula, the fibre count, the local-homeomorphism contradiction, the density limit, and the projective intersection arguments.

Run the single entry point with:

```sh
python3 -I verification/run.py
python3 -I -O verification/run.py
```

Each command authenticates every file under `verification/`, executes all exact checkers in normal, optimized, and hash-seed modes, and compares their standard output with the recorded output hashes. The expected final line is:

```text
RESULT: PASS convex-ternary-sextics exact verification
```
