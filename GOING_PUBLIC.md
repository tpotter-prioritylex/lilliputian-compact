# Before making this repository public

This repository was laid out so it can be made public with one visibility switch. Nothing in it, including its git history, comes from the restricted materials kept in `lilliputian-compact-restricted`. These are the checks to finish first. The items marked **Decision** are the author's to make.

## 1. The organizers' infohazard review

The Extreme Power Concentration Hackathon asked entrants not to publish their projects until the organizers' infohazard review is finished. Results were due Sunday, December 20, 2026.

- Wait for clearance, and apply any changes the reviewers ask for before the switch.
- This repository holds the contract studies, the step model and the paper. It holds no poisoning code, no poisoned data, no model weights and nothing from the organizers' hackathon-only models. Those stay in the restricted repository.

## 2. Which PDF was submitted

The hackathon form's confirmation page did not show which PDF was uploaded. `paper/Lilliputian_Compact_R14.pdf` is the last build (December 18, 2026, about 3:02 PM Denver time, after the final abstract change). **Decision:** confirm it matches the submitted file, or add the submitted file beside it as `Lilliputian_Compact_submitted.pdf`.

## 3. Licenses (none chosen yet)

**Decision.** A common choice for research like this, and the one used for the earlier verification-tool plan:

- Code (`*.py`, `*.sh`, `Makefile`): Apache License 2.0
- Paper, figures and the author's own coded data: CC BY 4.0

Add a `LICENSE` file (and, if splitting, a `LICENSE-docs` file) and fill in the `license` line in `CITATION.cff`.

Third-party files that keep their own terms:

- `paper/build/tools/fonts/`: Old Standard TT, SIL Open Font License, which allows redistribution with the font.
- `paper/build/tools/ref_apart.docx`: the Word style file copied from Apart Research's hackathon submission template. Confirm Apart is content for it to be posted, or replace it with a plain style file (the paper's look would change).

## 4. Short quotations from provider contracts

No full contract document is in this repository. The coded data does carry short verbatim excerpts, usually one or two lines with a line locator, as evidence for each code:

- `study1-contracts/population/codes/*.jsonl` (the `ev` field)
- `study1-contracts/second-model/codex_codes.csv` (the `ev` column)
- `study1-contracts/recode-appendix-O/out_*.csv` (the `quote` column)
- `study1-contracts/audit-rights/confidentiality_38.csv` (quote columns)
- `study1-contracts/attorney-spot-check/` (clauses of up to about 80 words)
- `study1c-consumers/study1c_codes.csv`, `study1c_review_sheet.*` and `method/raw/*.json`

**Decision:** keep them (they let readers check each code against the source), or strip the quote fields before the switch. Stripping breaks the scripts that read them (`fig_table2.py`, `agreement/bi.py`, `agreement/s2.py`) and loses the evidence trail, so it would need a small rewrite. Because the history would still hold the quotes, stripping means publishing a fresh repository rather than flipping this one.

The full contract texts are in the restricted repository. Their redistribution rights are unclear and are not decided here.

## 5. Working notes inside research records

A few research records still contain process notes. **Decision:** keep them as the record, or trim them.

- `study1-contracts/attorney-spot-check/results.md` names the coordinating assistant's scoring rule and the author's final decision on items 5 and 9.
- `study1c-consumers/study1c_results_memo.md` and `study1c_draft_methods_results.md` are working memos written while drafting.
- `study1-contracts/second-model/RUN_SUMMARY.md` is the second model's own run report.

## 6. Figures 1 and 2

These two diagrams have no script. The project notes record that ChatGPT redraws of diagram options were made on December 17. Confirm where the final images came from, so the release can credit them correctly.

## 7. The paper's Code and Data section

The paper says the scripts "will be released as a public resource library on GitHub after the organizers' infohazard review." Once public, a later version of the paper can give this repository's address.

## 8. Checks already done (December 19, 2026)

- Credential scan of every file before the first push, for API keys, access tokens, private keys, passwords and login details: none found.
- No personal email addresses, phone numbers or account numbers in any file. The only email addresses are providers' published contact addresses inside quoted contract text, such as an arbitration opt-out address.
- `make verify` from a fresh clone: data figures matched pixel for pixel, rebuilt PDF text matched exactly.

Run the scan again before the switch if anything is added.

## 9. The switch

On GitHub: Settings, General, Danger Zone, Change repository visibility, Make public. Or:

```
gh api -X PATCH repos/tpotter-prioritylex/lilliputian-compact -F private=false
```

Leave `lilliputian-compact-restricted` private.
