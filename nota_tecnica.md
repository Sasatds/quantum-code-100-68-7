# An Explicit Pure Binary Quantum Stabilizer Code `[[100, 68, 7]]_2`

**Author:** Salvador Torres Gomis  
**Affiliation:** Independent Researcher, Spain  
**ORCID:** 0009-0005-7941-3127  
**Date:** December 29, 2026  

## Abstract

We present an explicit pure binary stabilizer quantum error-correcting code with parameters `[[100, 68, 7]]_2`, encoding $k = 68$ logical qubits into $n = 100$ physical qubits with exact minimum distance $d = 7$. The code is defined by a $32 \times 200$ binary symplectic generator matrix $H = [H_X \mid H_Z]$ of full $\mathbb{F}_2$-rank $r = 32$ satisfying $H_X H_Z^T + H_Z H_X^T = 0 \pmod 2$. Exhaustive Meet-in-the-Middle enumeration over all $\sum_{w=0}^{3} \binom{100}{w} 3^w = 4{,}410{,}751$ phase-free Pauli operators of weight at most 3 finds that all syndromes are pairwise distinct, so the code is pure and $d \ge 7$. An explicit weight-7 Pauli operator in $N(S) \setminus S$ proves $d = 7$ exactly. On December 29, 2026, `codetables.de` still lists lower bound $6$ for $(n, k) = (100, 68)$.

## 1. Mathematical Result

The certificate file is `cand_n100_k68_d7.txt`, SHA-256 `6ec67678c19fbbb0ef873ef394682f5caad9eceb849ca77b760af7f1b38e0240`.

1. The 32 generators commute and are linearly independent, so $k = 100 - 32 = 68$.
2. All $4{,}410{,}751$ Pauli operators of weight at most $3$ have distinct syndromes. Hence no nonzero element of the symplectic dual has weight $\le 6$: the code is pure and $d \ge 7$.
3. The operator
   `XZZIIIIIIXIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIZIIIIIIIIIIIIIZIIIIIIIIIIIIIIIIIIIIIXIIIIIIIIII`
   has weight 7, lies in $N(S)$, and does not lie in $S$. Hence $d = 7$ exactly.
   A second independent checker found another weight-7 logical:
   `IIIIIIIIIIIIIIIXIIIIIIIIIIIIIIIIIIIIIZIXIIIIIIIIIIIIIIIXIIIIIIYIIIIIIIIIIYIIIIIXIIIIIIIIIIIIIIIIIIII`.

## 2. Construction

Found on December 29, 2026 by the parallel computational search (seed `20261229005`, 8 threads). The run log records that the solution came from the search, and that $0$ candidates were repaired. The solution timestamp in `eventos.log` is 10:54:40 UTC, i.e. 11:54 hora de Madrid.

The search method is not new. It follows the random-encoder expurgation approach of Girard [4], the subset-exact GF(2) expurgation of Marchesi [5] and the hybrid affine subset-exact expurgation of Li [6]. The search program is an extended C++ engine that includes portions adapted from Marchesi's published code. The verifier `verify_mitm.c` is Marchesi's. What is new here is the explicit code found by our search. The search was carried out with the assistance of AI agents.

## 3. Verification

| Verifier | Result |
|---|---|
| `verify_mitm.c` | `rank=32/32`, `visited=4410751/4410751`, `bad=0`, `pure=True`, PASS |
| `validar_codigo.py` | rank 32, k 68, commuting, `d_lower_bound` 7 |
| `testigo_w7` | weight-7 witness, exit 0 |
| `verify_standalone.py` | PASS, d = 7 exact |
| `verify_minimal.py` | PASS |
| `comprobacion_mate.py` | commuting True, rank 32, 4,410,751 distinct syndromes, weight-7 logical witness |

## 4. Priority, short form

Lengthening `[[99, 67, 7]]_2` yields `[[100, 67, 7]]_2`, not `[[100, 68, 7]]_2`. The comparison with the `[[102, 70, 7]]_2` code listed on codetables.de is reported in the description of the Zenodo record.

## References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, https://www.codetables.de/ (accessed December 29, 2026).
2. A. R. Calderbank, E. M. Rains, P. W. Shor, and N. J. A. Sloane, *Quantum Error Correction via Codes over GF(4)*, IEEE Trans. Inform. Theory 44(4), 1369–1387 (1998).
3. D. Gottesman, *Stabilizer Codes and Quantum Error Correction*, Ph.D. thesis, Caltech (1997).
4. Girard, M. *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*, arXiv:2611.08744 (2026).
5. Marchesi, M. *Breaking 72 Records in Grassl's Quantum Code Tables on a Laptop via Subset-Exact Expurgation*, Zenodo (2026), https://doi.org/10.5281/zenodo.25215058; code: https://github.com/marcomarchesi/qecc
6. Li, Z. *201 New Pure Binary Quantum Stabilizer Code Distance Records (d = 8..12) via Hybrid Affine Subset-Exact Expurgation*, v2.0.0 (2026), https://github.com/kingsgold/quantum-codes-distance-records
