# Study 2: how many planted loyalties each design halts

An illustrative two-stage probability model, per 100 frontier models carrying a secret loyalty. Every value is a stated assumption, not a measurement. `study2_prob_params.csv` lists each parameter with its range and its source, or "chosen, no source". Paper: Sections 4 and 5, Appendices C and M.

Designs: the Compact (10,000 standard holders), three large buyers, and the largest buyer alone.

- **Stage 1, panel audit (term e).** The panel finds the loyalty with chance d (0.7 when planted in fine-tuning data, panel A; 0.1 when planted through a few pretraining documents, panel B). A suit follows with chance P(suit) = (1 - c_state) x [1 - (1 - (1 - b) x u)^n], and a court halts with chance r6 = 0.75.
- **Stage 2, holders find what the audit missed.** Holders request a check with chance 1 - (1 - s x a)^n, the panel confirms with chance g x d2 (the code calls d2 `d_conf`), then the same suit and court steps.

Run each from this folder. `make study2` at the repository root runs them all and checks that no output file changed.

| Script | What it prints or writes | Paper |
|---|---|---|
| `fig_two.py` | Defines `run(ht, n, d1)`, the step model. Running it draws an earlier two-panel layout, `fig_two.png` | Appendix C |
| `fig_side.py` | Draws Figure 3 of the paper (`fig_side.png`, copied to `paper/figures/fig5_two_panel.png`). Panel A still at large 35 / 80 / 95, panel B 52 / 97 / 99 | Figure 3 |
| `suit_fix_check.py` | Halts with the corrected suit equation: Compact 64.58, three buyers 19.75, largest 5.10; panel B 48.25 / 3.09 / 0.75 | Section 4 |
| `voluntary_compliance.py` | If labs obey a published finding without a suit: confirmed 88.77 / 70.34 / 70.11 (A), 66.32 / 11.01 / 10.34 (B) | Section 4, Appendix C |
| `equal_reach_d2.py` | Committed buyers with equal reach, and d2 at 0, 0.1, 0.35 and 0.7 | Section 5, Appendix C |
| `sensitivity_c4.py` | Writes `sensitivity_c4.csv` | Table C4 |
| `sensitivity_oneway.py` | Writes `sensitivity_oneway.csv`: 15 inputs at low and high values, ranking never changes | Table C5 |
| `fig5_caught.py` | An earlier figure layout, kept for reference | |
| `term_e_check/` | The fixed-rule scoring of 18 attack cases (`rescore.py`, `rescore.csv`) and the rescore with term (e) applied (`rescore_term_e_check.py`, outputs in `out/`) | Table C1, Appendix M |
