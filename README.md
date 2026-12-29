# Pure Binary Quantum Stabilizer Code `[[100, 68, 7]]_2`

Explicit construction and exhaustive exact verification of a **pure binary stabilizer quantum error-correcting code** with parameters **`[[100, 68, 7]]_2`** ($n = 100$ physical qubits, $k = 68$ logical qubits, $r = 32$ independent stabilizer generators, exact minimum distance $d = 7$).

- **Author:** Salvador Torres Gomis (ORCID [0009-0005-7941-3127](https://orcid.org/0009-0005-7941-3127); Independent Researcher, Spain)
- **Date:** December 29, 2026
- **Generator file SHA-256:** `6ec67678c19fbbb0ef873ef394682f5caad9eceb849ca77b760af7f1b38e0240`
- **Zenodo DOI:** [10.5281/zenodo.25755270](https://doi.org/10.5281/zenodo.25755270) (all versions; resolves to the latest)
- **Related:** `[[99, 67, 7]]_2`, DOI [10.5281/zenodo.25718951](https://doi.org/10.5281/zenodo.25718951)

## Status note

The comparison with the `[[102, 70, 7]]_2` code listed on codetables.de (whether it can be shortened twice to `[[100, 68, 7]]_2`) is reported in the description of the Zenodo record, which is kept up to date.

## Summary of Result

| Parameter | Value |
|---|---|
| Code parameters | `[[100, 68, 7]]_2` (pure) |
| Physical qubits ($n$) | 100 |
| Logical qubits ($k$) | 68 (rate $k/n = 68/100 = 0.68$) |
| Stabilizer rank ($r$) | 32 (full $\mathbb{F}_2$-rank, 0 redundant rows) |
| Minimum distance ($d$) | **7 (exact)** |
| Purity | **Pure** |
| Exhaustive MITM ball ($w \le 3$) | 4,410,751 Pauli operators, **0 syndrome collisions** |
| Weight-7 logical witness | `XZZIIIIIIXIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIZIIIIIIIIIIIIIZIIIIIIIIIIIIIIIIIIIIIXIIIIIIIIII` |
| Second independent witness | `IIIIIIIIIIIIIIIXIIIIIIIIIIIIIIIIIIIIIZIXIIIIIIIIIIIIIIIXIIIIIIYIIIIIIIIIIYIIIIIXIIIIIIIIIIIIIIIIIIII` |
| Best lower bound on `codetables.de` (checked December 29, 2026) | $d = 6$ (upper bound 10) |

## Instant Independent Verification (Python 3 stdlib only)

```bash
python3 verify_standalone.py cand_n100_k68_d7.txt
```

Expected output:
```text
PASS: Pure binary stabilizer code [[100, 68, 7]]_2 certified
  File SHA-256 : 6ec67678c19fbbb0ef873ef394682f5caad9eceb849ca77b760af7f1b38e0240
  Parameters   : n=100, r=32, rank=32, k=68, commuting=True
  MITM (w<=3)  : visited=4410751/4410751, collisions=0 (pure, d>=7)
  Witness (w=7): weight=7, in_normalizer=True, in_stabilizer=False => d=7 exact
```

The second independent checker needs NumPy and expects the file name `certificado_n100_k68_d7.txt` in the working directory:

```bash
cp cand_n100_k68_d7.txt certificado_n100_k68_d7.txt
python3 comprobacion_mate.py
```

## Repository Contents

- `cand_n100_k68_d7.txt` — 32 binary symplectic stabilizer generators in `X_bits|Z_bits` format (100 bits each).
- `testigo_w7.txt` — weight-7 logical witness from the certification log.
- `testigo_w7_mate.txt` — different weight-7 logical witness found by the second independent checker.
- `verify_standalone.py` — zero-dependency Python 3 verifier (commutation, rank, exhaustive MITM, witness).
- `verify_minimal.py` — minimal independent verifier for commutation, rank, and witness.
- `comprobacion_mate.py` — second independent checker (NumPy).
- `verify_mitm.log`, `testigo_w7.log`, `validar_codigo.json`, `comprobacion_mate.log` — certification records.
- `nota_tecnica.md` — technical note.
- `SHA256SUMS` — checksums of the files in this folder.
- `LICENSE` — MIT, copied from the `[[99, 67, 7]]` repository.

## Method and credits

The search method is not new. It follows the random-encoder expurgation approach of Girard, the subset-exact GF(2) expurgation of Marchesi and the hybrid affine subset-exact expurgation of Li. The search program is an extended C++ engine that includes portions adapted from Marchesi's published code. The verifier `verify_mitm.c` is Marchesi's. What is new here is the explicit code found by our search. The search was carried out with the assistance of AI agents.

- Girard, M. *Random encoders and expurgation improve 1,873 entries of the Grassl qubit code tables*, arXiv:2611.08744 (2026).
- Marchesi, M. *Breaking 72 Records in Grassl's Quantum Code Tables on a Laptop via Subset-Exact Expurgation*, Zenodo (2026), https://doi.org/10.5281/zenodo.25215058; code: https://github.com/marcomarchesi/qecc
- Li, Z. *201 New Pure Binary Quantum Stabilizer Code Distance Records (d = 8..12) via Hybrid Affine Subset-Exact Expurgation*, v2.0.0 (2026), https://github.com/kingsgold/quantum-codes-distance-records

## Relation to `[[99, 67, 7]]_2`

Lengthening `[[99, 67, 7]]_2` gives `[[100, 67, 7]]_2`, because lengthening preserves $k$. It does not give `[[100, 68, 7]]_2`.

## License

CC-BY-4.0 (data and technical note) / MIT (verification scripts), matching the `[[99, 67, 7]]` package.
