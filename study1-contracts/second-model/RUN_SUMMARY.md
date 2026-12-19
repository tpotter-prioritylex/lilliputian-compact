# Independent coding of published AI supplier texts

383 of 384 records passed validation. The run covered 383 separately reviewed packets and one verified duplicate. The number of unresolved records after the permitted retry was 1.

## Run and coverage

- Requested model `gpt-6.3-astra` at high reasoning effort. Each invocation used a fresh, ephemeral, read-only Codex session with a single numbered packet, the record ID, the codebook and reviewer instructions. No prior assessments were used.
- Review period in UTC ran from 2026-12-17T06:29:25.212Z to 2026-12-17T06:45:53.248Z.
- 386 invocations, 3 records rerun once, 4 failed attempts, and 4 attempts with 4 quote misses. A miss means the citation could not be matched to the numbered lines after normalizing whitespace.
- The 383 validated rows contain 2,733 checked evidence entries including the duplicate. All validated reviewers reported full coverage. The checks establish text matches and format compliance. Whether a quote supports a particular interpretation remains a judgment.
- ms-gov-20251218 copies ms-gov-20251119. The packet bytes matched exactly. Only record_id and the copy note differ. The copy has zero invocations.
- The supplied template determines row order and the record_id key. The run log has one line per attempt plus one copy line. The out folder preserves the last raw answer for each reviewed record. The attempts folder holds each raw response as text and the associated validation metadata.

## Records requiring attention

The main tables exclude the entire row for each final failure. The CSV preserves the last complete response without editing any codes or citations. A supplementary table reports the raw Y shares including flagged rows.

- go-special-20240409 | quote miss unilateral_change

The complete unilateral_change quotation occurs in go-special-20240409, but the cited range L464-L467 does not contain all of it. The original citation remains unchanged.

## Reruns

| Record | First attempt | Second attempt |
| --- | --- | --- |
| go-special-20231024 | quote miss unilateral_change | Passed |
| go-special-20240312 | quote miss unilateral_change | Passed |
| go-special-20240409 | quote miss unilateral_change | quote miss unilateral_change |

## Field results

The denominator is all 383 validated records, including the copied row. Uncertain codes remain in the denominator. N includes silence and express exclusions. The results describe the supplied texts only. No comparison with another coder was performed.

| Field | Y | N | U | Y share |
| --- | ---: | ---: | ---: | ---: |
| security | 262 | 121 | 0 | 68.41% |
| audit_reports | 79 | 304 | 0 | 20.63% |
| buyer_audit | 41 | 342 | 0 | 10.70% |
| eval_testing | 111 | 272 | 0 | 28.98% |
| ip_indemnity | 237 | 145 | 1 | 61.88% |
| output_indemnity | 103 | 280 | 0 | 26.89% |
| buyer_indemnifies | 246 | 137 | 0 | 64.23% |
| unilateral_change | 293 | 90 | 0 | 76.50% |
| compelled_disclosure | 179 | 204 | 0 | 46.74% |
| compelled_notice | 105 | 278 | 0 | 27.42% |
| model_change_notice | 209 | 174 | 0 | 54.57% |
| impartiality | 5 | 378 | 0 | 1.31% |
| training_integrity | 5 | 378 | 0 | 1.31% |
| safety_conduct | 122 | 261 | 0 | 31.85% |
| reach_beyond | 42 | 341 | 0 | 10.97% |
| pre_run_check | 0 | 383 | 0 | 0.00% |
| tpb_excluded | 86 | 297 | 0 | 22.45% |
| arbitration | 73 | 310 | 0 | 19.06% |

The four categorical fields have no Y value. Counts and shares use the same denominator.

| Field | Value | Count | Share |
| --- | --- | ---: | ---: |
| doc | terms | 123 | 32.11% |
| doc | product | 186 | 48.56% |
| doc | dpa | 38 | 9.92% |
| doc | policy | 14 | 3.66% |
| doc | government | 17 | 4.44% |
| doc | other | 5 | 1.31% |
| cd_training | restricted | 133 | 34.73% |
| cd_training | services_only | 56 | 14.62% |
| cd_training | choice | 24 | 6.27% |
| cd_training | permitted | 26 | 6.79% |
| cd_training | silent | 128 | 33.42% |
| cd_training | na | 16 | 4.18% |
| audit_scope | blank | 342 | 89.30% |
| audit_scope | data | 38 | 9.92% |
| audit_scope | model | 3 | 0.78% |
| liability_cap | cap | 267 | 69.71% |
| liability_cap | disclaim | 10 | 2.61% |
| liability_cap | none | 106 | 27.68% |

## Raw Y shares including flagged responses

This table uses all 384 complete CSV responses. It includes the duplicate and retains codes that failed validation.

| Field | Raw Y | Raw Y share |
| --- | ---: | ---: |
| security | 263 | 68.49% |
| audit_reports | 79 | 20.57% |
| buyer_audit | 41 | 10.68% |
| eval_testing | 112 | 29.17% |
| ip_indemnity | 238 | 61.98% |
| output_indemnity | 104 | 27.08% |
| buyer_indemnifies | 247 | 64.32% |
| unilateral_change | 294 | 76.56% |
| compelled_disclosure | 179 | 46.61% |
| compelled_notice | 105 | 27.34% |
| model_change_notice | 210 | 54.69% |
| impartiality | 5 | 1.30% |
| training_integrity | 5 | 1.30% |
| safety_conduct | 122 | 31.77% |
| reach_beyond | 42 | 10.94% |
| pre_run_check | 0 | 0.00% |
| tpb_excluded | 86 | 22.40% |
| arbitration | 73 | 19.01% |

## Input fingerprints

SHA-256 hashes identify the files used for this run.

- frontier-baseline.zip `df9abe3fec00edac0d9281cbb5ca9e649d06a02703fb3ab4dd892e0fea3e551b`
- prompt.md `a050c1ce5a0e75b59a2458ac375d193ed910910498df8290dc95438e64298ddf`
- codebook.md `2b4de792cf0703833dae7ab676e3bd79b8216b1d00051723e630f5fd76860b3d`
- output_template.csv `c20de1fc242a53a4bd475a8bec228df0a1815823cb43dfe55c7bd4e83d58cdb8`
