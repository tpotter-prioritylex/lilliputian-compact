# The Lilliputian Compact

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25458808.svg)](https://doi.org/10.5281/zenodo.25458808)

**How Independent Buyer Contracts Can Expose and Halt Secretly Loyal AI Models**

Thomas Potter (PriorityLex). **3rd place, Extreme Power Concentration Hackathon (EA Netherlands), December 2026.** Judges' score 11.8: impact and innovation 4.0, execution quality 3.8, presentation and clarity 4.0. The judges cited its original evidence and "a concrete proposal that buyers could start asking for now."

[Read the paper (PDF, 37 pages)](paper/Lilliputian_Compact_R14.pdf) · [The five contract terms](TERMS.md) · [How to cite](#how-to-cite)

## The idea

Whoever controls a frontier model's training could plant a secret loyalty: hidden control that serves an owner's, an insider's or a state's bid for power. Tests of a model's outputs can miss a loyalty that checks of its training data would find. Yet across 384 published versions of 66 AI contracts from five providers and the U.S. government, none lets a buyer check training inputs, and none of 38 audit-right versions expressly permits publishing findings.

The Lilliputians held Gulliver with thousands of small ropes. The Compact works the same way through five contract terms that any buyer can write into its own contract with a lab. Every buyer whose contract carries the terms becomes a holder, with the power to request an audit of training inputs by an independent panel, see the panel's findings published and sue to halt a model found to carry a secret loyalty. The panels also audit every frontier-scale training run without waiting for a request. Each holder's rights are its own, so a lab cannot end them by settling with one buyer or with its largest customer.

Three large buyers that adopt the terms and pledge to sue on every finding would already be a real gain over today, when no published contract carries these terms. Many holders do better, because more of them notice what an audit misses and no owner can buy them all off. Under the paper's stated assumptions, the Compact halts 65 of 100 loyalties planted in fine-tuning data with 10,000 holders, against 20 with three large holders and 5 with only the largest buyer. When the loyalty hides in pretraining data, where audits mostly fail, it halts 48, against 3 and fewer than 1.

## Who can act now

Procurement and supply-chain associations can publish model contract terms for their members. Labs can accept the terms as a common standard that binds every adopting lab equally. Auditors can build the capacity a panel needs, starting with provenance records, then post-training data scans and proof-of-training-data checks. Buyers and their counsel can start from [TERMS.md](TERMS.md), which is in the public domain and free to copy into any contract.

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

The full contract texts, the data-poisoning protocol and the experiments run with the organizers' hackathon-only model organisms are kept private. Redistribution rights to the full contract texts are unclear, and the poisoning materials write poisoned training data. Scripts that need the full texts say so in their folder's README:

- `study1-contracts/population/condense.py` and `add_record.py` (made the condensed texts the coder read)
- `study1-contracts/attorney-spot-check/build_spotcheck.py` (drew the spot-check clauses)
- `study1c-consumers/method/` (built the Study 1C codes)

Their outputs are committed, so every number in the paper can be checked from this repository without them. The coded data keeps short quotations from each contract, with line locators, as the evidence for each code.

The paper's Figures 1 and 2 are diagrams with no script. The PNGs in `paper/figures/` are the masters.

## About the author

Thomas Potter is an AI architect at PriorityLex and a licensed Colorado attorney whose background includes corporate contract management for large energy, materials and airline companies. [LinkedIn](https://www.linkedin.com/in/thomas-potter-3bb0386/) · [GitHub](https://github.com/tpotter-prioritylex)

He welcomes contact from purchasing groups, labs, auditors and researchers interested in adopting the terms or running the experiments in Section 6 of the paper.

## How to cite

Potter, T. (2026). *The Lilliputian Compact: How Independent Buyer Contracts Can Expose and Halt Secretly Loyal AI Models.* PriorityLex. https://doi.org/10.5281/zenodo.25458808

GitHub's "Cite this repository" button gives the same citation in other formats, from [CITATION.cff](CITATION.cff).

## License

- Code (`*.py`, `*.sh`, `Makefile`): [Apache License 2.0](LICENSE).
- The paper, figures and the author's coded data: [CC BY 4.0](LICENSE-docs).
- The five contract terms in [TERMS.md](TERMS.md): [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), public domain.

Quotations from provider contracts remain the providers' and appear for research and commentary. The Old Standard TT font in `paper/build/tools/fonts/` keeps its SIL Open Font License. The Word style file in `paper/build/tools/` adapts the layout of Apart Research's paper template.
