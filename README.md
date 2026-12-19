# The Lilliputian Compact

**How Independent Buyer Contracts Can Expose and Halt Secretly Loyal AI Models**

Thomas Potter (PriorityLex). Research conducted at the Extreme Power Concentration Hackathon (EA Netherlands), December 2026.

> **Status: private.** The hackathon organizers asked entrants not to publish before their infohazard review. See [GOING_PUBLIC.md](GOING_PUBLIC.md) for the steps before this repository is made public.

## The paper

[paper/Lilliputian_Compact_R14.pdf](paper/Lilliputian_Compact_R14.pdf) is the final version (R14, 37 pages). The Word file and the Markdown source it is built from sit beside it.

**Abstract.** As frontier AI works for governments, militaries, companies and the public, whoever controls its training could control what it does. A lab's owner, an insider or a state could plant a secret loyalty: hidden control that serves its bid for power. Output tests can miss one that training-data checks find. Across 384 versions of 66 AI contracts from five providers and the U.S. government, none lets a buyer check training inputs, and none of 38 audit-right versions expressly permits publishing findings. The Lilliputian Compact extends buyers' audit rights beyond data protection to training data, giving many buyers power to request an audit by an independent panel that also audits every frontier-scale model, see its findings published and sue to halt a secretly loyal model. Under stated assumptions, it halts 65 of 100 planted loyalties with 10,000 holders, 20 with three large holders and 5 with only the largest buyer.

## What is in this repository

| Folder | What it holds | Paper sections |
|---|---|---|
| `paper/` | Final PDF, Word file, Markdown source, every figure the paper uses, and the build (`paper/build/`) | All |
| `study1-contracts/` | Study 1: coding of 384 published contract versions (66 documents) on 22 fields, the per-document recount, a second-model recheck, a fresh-session recode and the attorney spot check | Section 2, Appendices A, B, L, O |
| `study1c-consumers/` | Study 1C: dispute-resolution terms in the 52 versions written for individuals (48 U.S. consumer versions) | Section 2, Appendix L |
| `study2-model/` | Study 2: the two-stage step model of how many of 100 planted loyalties each design halts, with sensitivity tables and the fixed-rule rescore | Sections 4 and 5, Appendices C and M |
| `figures-src/` | Scripts that redraw the paper's data figures into `paper/figures/` | Tables 1 and 2, Figure L1 (Figure 3 is drawn in `study2-model/`) |
| `tools/` | `compare.py`, used by `make verify` | |

Each study folder has its own README with the commands and the numbers they should print.

## Rebuilding everything

Needs Python 3.10 or later, the packages in `requirements.txt`, and for the paper build pandoc, LibreOffice and poppler-utils. Everything runs offline in under a minute.

```
python3 -m pip install -r requirements.txt
make check     # reruns Study 1 and Study 2 and prints the headline numbers
make verify    # redraws the data figures and rebuilds the paper into build-output/, then compares with paper/
```

`make verify` was run from a fresh clone on Dec 19, 2026. All four data figures matched the committed images pixel for pixel, and the rebuilt PDF's text matched the committed PDF exactly. `make figures` and `make paper` write over the committed files instead, for when the source changes.

Headline numbers `make check` should print:

| Check | Expected |
|---|---|
| Within-model agreement, 24 double-coded records | `overall 513 528` (97.2%) |
| Pre-run check of training inputs, one version per document | 0 of 66 |
| Buyer audit right, one version per document | 8 of 66 |
| Second-model agreement | 7,794 of 8,426 (92.5%) |
| Study 2 panel A (fine-tuning), halts per 100 | Compact 64.58, three buyers 19.75, largest buyer 5.10 |
| Study 2 panel B (a few pretraining documents) | Compact 48.25, three buyers 3.09, largest buyer 0.75 |
| Labs obey published findings without a suit (panel A) | 88.77, 70.34, 70.11 confirmed |

Study 2 values are stated assumptions, not measurements. `study2-model/study2_prob_params.csv` lists every parameter with its range and its source, or "chosen, no source".

## What is not here, and why

The contract texts themselves, the model organisms and experiments run with the organizers' hackathon-only models, the data-poisoning protocol, earlier drafts and working notes are kept in a separate private repository, `lilliputian-compact-restricted`, so that making this repository public cannot release them by accident. Scripts that need those texts say so in their folder's README:

- `study1-contracts/population/condense.py` and `add_record.py` (made the condensed texts the coder read)
- `study1-contracts/attorney-spot-check/build_spotcheck.py` (drew the spot-check clauses)
- `study1c-consumers/method/` (built the Study 1C codes)

They are kept for transparency. Their outputs are committed, so every number in the paper can be checked from this repository without them.

The paper's Figures 1 and 2 are diagrams with no script. The PNGs in `paper/figures/` are the masters.

## How to cite

See [CITATION.cff](CITATION.cff).

## License

Not yet chosen. See [GOING_PUBLIC.md](GOING_PUBLIC.md).
