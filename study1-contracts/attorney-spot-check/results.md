# Attorney spot check of the contract codes: results (Dec 18, 2026)

Sheet: "Lilliputian Compact: attorney spot check" (Google Sheet, owner only). Answers read from the sheet at 1:45 PM MT. Key: answer_key.csv. Scored rows: scored.csv. Sample: sample_manifest.json (seed 20261218).

Design: 48 claim-clause pairs from 30 versions (one version from each of the 9 documents with a buyer audit right, 3 questions each, plus 21 versions stratified by provider with the training-input question, 3 of them U.S. consumer versions), and 2 planted control clauses. 12 of the 48 claims stated the opposite of the code. The coder (the author, a licensed Colorado attorney) saw only the claim and a clause of at most about 80 words.

## Results

| Question | Pairs | Agree (dropdown) | Agree (two noted doubts counted as Unclear) |
|---|---|---|---|
| Audit reaches training inputs | 30 | 29 | 27 |
| Buyer has any audit right | 9 | 9 | 9 |
| Clause lets buyer publish findings | 9 | 8 | 8 |
| All | 48 | 46 (96%), pooled kappa 0.87 | 44 (92%), pooled kappa 0.77 |

Controls: both caught (Yes on 35 and 36). Reversed claims: 11 of 12 answered in agreement with the code.
Per-question kappa is not informative: within each question the codes take one value (all No, all Yes, all No), so kappa is 0 or undefined whatever the agreement, as in Table O1.

## Disagreements

| Item | Version | Code | Claim shown | Answer | Note |
|---|---|---|---|---|---|
| 26 | Takoma Park, Google Workspace via SADA, 2024-04-10 | Publish: No | "This clause does not let the buyer publish its audit findings." | No | none. Clause: allow for and cooperate with audits, including inspections, by Customer or its auditor. This is the one audit-right version with no confidentiality wording. |
| 46 | Proposed GSA AI terms (draft) | Training inputs: No | "This clause lets the buyer check the provider's training inputs." | Yes | none. Clause: Government may run automated assessments of the AI system as deployed, at any time. |
| 5 | Anthropic DPA, 2025-02-24 | Training inputs: No | "The audit right in this clause does not reach the provider's training inputs." | Yes, with note | "Unclear if scope agreeable to Anthropic includes access to their training inputs. Probably no." |
| 9 | Anthropic US K-12 terms, 2026-08-28 | same | same | Yes, with note | same note |

Items 5 and 9 count as agreement by the dropdown and as Unclear under the coordinator's rule. Under that rule: 4 disagreements, 2 Unclear and 2 flat (one Yes, one No).

## Final count (his decision, Dec 18, 1:48 PM MT)
Thomas confirmed items 5 and 9 are Yes: he reread them after finishing the other rows and changed his answer. Report 46 of 48 (96%, pooled kappa 0.87). Items 5 and 9 agree with the codes. Their notes ("Unclear ... Probably no.") were written before that final reread. The sheet is left as he marked it.

### Study 1A sentence (for R14)
In a blind spot check of 48 claim-and-clause pairs from 30 randomly drawn versions, with 12 claims reversed and two planted controls, the author, a licensed attorney, agreed with the codes on 46 (96%, pooled κ = 0.87), including 11 of the 12 reversed claims, caught both controls and differed on two, reading Takoma Park's contract, which has no confidentiality wording, as letting the buyer publish and a draft GSA right to test the deployed system as a check of training inputs (Appendix O).

### Appendix O addition (for R14)
**Attorney spot check.** The author, a licensed attorney, judged 48 claim-and-clause pairs from 30 versions drawn at random (seed 20261218): one version from each of the 9 documents with a buyer audit right, asked about training inputs, any audit right and publishing, and 21 more versions stratified by provider, asked about training inputs. He saw only the claim and a clause of about 80 words, not the codes. 12 claims stated the opposite of the code, and two planted control clauses clearly allowed a training-data audit. He agreed with the codes on 46 of 48 (96%, pooled κ = 0.87): 29 of 30 on training inputs, 9 of 9 on audit rights and 8 of 9 on publishing. He caught both controls and agreed on 11 of the 12 reversed claims. A κ for each question is not informative because the codes take one value within each question. On two Anthropic audit clauses (the data processing addendum and the K-12 terms) his notes called the negotiated scope unclear. His final answer after rereading them is that the audit does not reach training inputs.

| Version | Field | Code | Attorney | How the paper handles it |
|---|---|---|---|---|
| Takoma Park, Google Workspace via SADA (2024) | Buyer may publish findings | No | Yes | The contract has no confidentiality wording, so nothing in it stops the buyer from publishing, though no clause grants that expressly. The text now says so. |
| Proposed GSA AI terms (draft) | Buyer can check training inputs | No | Yes | The clause lets the government test the deployed system. Under the paper's definition that is not a check of training inputs, so the code stays. The draft is not in force. |

**Limit, fix and test.** The attorney is the author, so this is self-review, not an independent check. Fix: an independent attorney codes the same 48 pairs. Test: agreement and κ against both the codes and the author.
