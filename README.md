# CMB polarization behind a mixture of warm dust layers

[17-page note](proof.pdf) · [Text](proof.md) · [Witnesses](certificate.json)

One Stokes component, a continuum of frequencies, a deterministic bound on the difference of two dust mixtures. The question asks for the sharp small-error exponent of the CMB amplitude ambiguity. The model and its units are in §§2–3. The proposed bounds place the liminf and limsup between 0.94458 and 0.96172. We do not know whether they coincide.

### Check the finite-error result first

Run from this directory using Python 3.10+ with assertions enabled. The independent integer calculation has no third-party dependencies.

```
python3 -B integer.py
```

At tolerance 0.000001, the quantity one million times the ambiguity lies strictly between **9.518901345823747476** and **9.518901345823747478**. The four dust atoms prove the lower inequality. A four-frequency filter bounds the hidden amplitude for all signed dust measures of total variation at most one. The stage that clears the denominators, subtracts a uniform Taylor error and checks positive Bernstein coefficients uses 31, 31, 31 and 30 final subintervals. See §§14–15.

The file uses decimal strings as exact rationals. The pairs in `dust` give inverse relative temperatures and signed weights; those in `filt` give frequencies and signed filter weights. `A` is the candidate amplitude, and `leak` bounds the absolute response to any single dust column. The checker targets these fixed numerical bounds and normalization. The small-error analytic results require separate mathematical review.

### Different verification route

With python-flint 0.9.0:

```
python3 -B verify.py
python3 -B controls.py
python3 -B exponents.py
```

The first uses Arb series at 224 bits and complex disk bounds on the original functions (§16). Its two pairs are (leaf count, maximum depth): (225,35) and (182,34). The remaining outputs enclose the two amplitude endpoints. The second checks rejection of three false certificates. The last evaluates the analytic exponent bounds with outward rounding at 192 bits.

### Discovery and limitations

To regenerate candidates in a separate copy, run `python3 fit.py` then `python3 refine.py`. These overwrite `trial.json` and `certificate.json` respectively. Versions used for the search: NumPy 2.5.5, SciPy 1.18.1 and mpmath. A grid fit is only an initial guess; the refinement assumes the four-contact pattern found here. Neither the grid nor the Newton solve is trusted in either verification.

The benchmark does not prove a sharp exponent or that exactly four nodes are optimal. This is a proposed idealized problem, not a statement about actual foreground levels. The [source section](proof.md#17-sources-scope-and-open-step) describes how it differs from current moment expansions and least-response methods.

[56 selected development records](development.jsonl) include [20 output excerpts](trace.jsonl), drafts and a failed refinement followed by explicit derivative updates. The manuscript can be reconstructed from the 17 section drafts. These are selected archival records, not a full transcript. Use the final files above to reproduce the checks.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers including supervision and computing resources, 50% each. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code, verification and writing. Text and data CC BY 4.0, code Apache-2.0.
