# Study 1: what published AI contracts give buyers

384 published versions of 66 AI contract documents from Anthropic, Google, Microsoft, OpenAI, xAI and the U.S. government, coded on 22 fields. Paper: Section 2 and Appendices A, B, L and O.

Run every command from the folder named. `make study1` at the repository root runs the main ones.

## population/: the coding and the counts

- `Archive_records_384.csv`: catalog of the 384 records (provider, document, audience, date, hashes of the source texts).
- `CODING_INSTRUCTIONS.md`: the codebook the coding runs used.
- `batches/b*.txt`: record ids per coding batch. `batches/double.txt`: the 24 records coded a second time, blind, as the within-model check.
- `codes/b*.jsonl`: the first coding exactly as returned, one JSON line per record per pass. Records coded twice appear twice. The `ev` field holds the quoted evidence with line locators.
- `population_codes.csv`: the 22-field matrix as a flat table.

```
python3 merge.py        # prints per-field agreement on the 24 double-coded records, then "overall 513 528" (97.2%)
                        # writes codes_first.json, byte-identical to codes_first.expected.json
python3 analyze.py      # joins codes to the catalog, writes pop.pkl (read by the scripts below and by figures-src/)
python3 -I google_recount.py pop.pkl ../second-model/codex_codes.csv
                        # one version per document (66): pre-run check in 0, buyer audit in 8;
                        # AI-specific promises by year 0, 0, 42, 45, 45, 47 percent (2017-21 to 2026)
```

`condense.py` made the condensed source texts the coder read and `add_record.py` added one late record. Both need the contract texts, which are not in this repository, and are kept to show how the inputs were made.

## second-model/: the recheck by a second model

`codex_codes.csv` is a recoding of 383 records by GPT-6.3 Astra in fresh read-only sessions, one packet each, with `codebook.md`, `prompt.md` and `output_template.csv` as given to it. `RUN_SUMMARY.md` is that run's own report. One record (go-special-20240409) failed its quote check and is excluded.

## agreement/: comparing the two codings

```
python3 agree.py        # per-field agreement and Cohen's kappa; writes m.pkl for the scripts below
python3 tot.py          # 7794 8426 0.925 (92.5%)
```

`bi.py` breaks down the buyer-indemnifies disagreements, `aud2.py` the audit fields by buyer type, `tab.py` Table A1. `both.py`, `s2.py` and `t3.py` also read `../population/pop.pkl`, so run `analyze.py` first. This is a recheck by a second model, not independent human validation.

## audit-rights/

`confidentiality_38.csv`: for each version with a buyer audit right, what it says about confidentiality of audit findings, with quotes. Source of "none of 38 audit-right versions expressly permits publishing findings."

## recode-appendix-O/

Two fresh Claude sessions recoded the publishing field for the 41 versions either coding marks as having a buyer audit right (`part_00`, `part_01` list the ids; `out_00.csv`, `out_01.csv` are the returns). See its README and Appendix O.

## attorney-spot-check/

The author's blind check of 48 claim-and-clause pairs from 30 randomly drawn versions (seed 20261218), with 12 reversed claims and 2 planted controls. `results.md` gives the result (46 of 48, pooled kappa 0.87), `scored.csv` the scored answers, `answer_key.csv` the key and `sample_manifest.json` the draw. `build_spotcheck.py` built the sheet from the contract texts, which are not in this repository. The attorney is the author, so this is self-review.
