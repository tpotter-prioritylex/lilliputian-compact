# Study 1C results memo: consumer arbitration and the term (d) halt remedy

Run on Dec 17, 2026 in the Compact task's cloud session, from the Study 1 population (frontier-baseline packets) and R8/data/population_codes.csv.

## Headline numbers

Sample: 52 consumer versions in 9 documents from Anthropic, Google, Microsoft, OpenAI and xAI (2020 to 2026). 48 govern US consumers. The other 4 are OpenAI's Europe terms (3) and a Microsoft change summary (1). Comparison set: 7 business documents from Anthropic, Google, OpenAI and xAI. Microsoft business terms were not coded.

| Measure | US consumer versions (of 48) |
|---|---|
| Must arbitrate | 25 (52%) |
| Arbitrator limited to relief for the one user | 20 of the 25 (other 5 silent) |
| Class or representative waiver | 34 (71%), including 9 xAI versions where the waiver applies in court |
| Court open with no class waiver | 14 (Anthropic 8, Google 6) |
| Public injunctive relief goes to court after arbitration | 4 (OpenAI since Jan 2024) |
| Public injunctive relief barred, court only if the bar is voided | 14 (Microsoft 13, xAI Sept 2024) |
| 30-day opt-out | 11 of the 25 (Microsoft never) |
| One-sided court exception for provider injunctions | 11 of the 25 (OpenAI 8, xAI 3) |
| Small claims exception | 24 of the 25 |
| Rules for many similar claims | 18 of the 25 |

Over time, counted per document (7 US contract documents, the version in force at each year end, so frequent revisers do not weigh more):

| Year | Documents | Arbitration | Class waiver |
|---|---|---|---|
| 2022 | 3 | 2 | 2 |
| 2023 | 6 | 4 | 4 |
| 2024 | 7 | 4 | 4 |
| 2025 | 7 | 3 | 4 |
| 2026 | 7 | 3 | 4 |

The one change is xAI, which moved to Texas courts by June 2025 and kept its class waiver, which expressly covers private attorney general actions. Where the barrier changed, it moved from forced arbitration to "sue only for yourself." (The earlier per-version count, 11 of 12 waivers in 2026, overstated this because 7 of those 11 are xAI revisions.)

Current: arbitration in 3 (Microsoft Services Agreement, Copilot through it, OpenAI). Class waiver in 4 (those 3 plus xAI). Court open with no waiver in 3 (Anthropic, Google ToS, Google Generative AI through the ToS).

Europe (all 51 contract versions, not 48, because OpenAI's Europe terms count here): home courts in 11 (8 xAI versions Sept 2024 to Aug 2026, 3 OpenAI Europe-terms versions), plus 4 OpenAI US versions that send Europe users to the separate Europe terms, Irish courts only in 4 (xAI since Sept 2026), arbitration in 5 (OpenAI 2022 to 2023, xAI 2023), not addressed in 26 because the Anthropic, Google and Microsoft packets are US editions, Google 2020 local courts in 1.

Business set: Anthropic's 3 business documents require arbitration and waive class actions, but say the clause "does not limit either party from seeking equitable relief" (an-service line 56), so a court order stays open. Google's 2 default to court (arbitration only in certain billing regions). OpenAI's business terms require arbitration and keep only IP and misuse claims for court, one-sided. xAI's require arbitration, limit relief to the customer and waive class actions. No business document has an opt-out window.

## What this changes for term (d)

Term (d) assumes a holder can reach a court and that the order can reach every user. For consumers at Microsoft, OpenAI and xAI one or both assumptions fail. Your point holds: consumer terms do carry protections (small claims, opt-outs, home courts in Europe, OpenAI's public-injunction severance), but none reaches a halt order, and removing the barriers needs negotiation, legislation, litigation or a third party. Two refinements: small claims mostly award money, and Microsoft's clause allows only individualized relief there (line 303). The opt-out frees a holder only at sign-up. OpenAI's and xAI's update opt-out only restores the earlier arbitration terms (OpenAI line 69, xAI 20250407 line 102).

Proposed fix to term (d), for you to evaluate:
1. Each signatory states the halt right expressly in each holder's contract and names holders as intended beneficiaries. Without this a holder may have no cause of action at all (Google's business terms, for example, confer no third-party benefits unless express).
2. Each signatory carves "halt claims" (a claim seeking an order to halt a model for carrying a secret loyalty) out of arbitration and out of class and representative waivers, in both consumer and business terms.
3. Each signatory agrees a halt order may cover every user, will not argue it must be limited to the plaintiff, and agrees that settling with one holder does not lift it.
4. A consumer group or a business holder may bring the halt claim for consumer holders.

Because deterrence needs only one holder who can reach court, step 4 matters most at OpenAI and xAI, where business buyers have no better route than consumers. Test for steps 1 to 4: attorney confirms a named holder could file the claim under the revised terms.

## Routes by barrier (authority status)

| Barrier | Negotiation | Legislation | Litigation | Regulator | Third-party holder |
|---|---|---|---|---|---|
| Must arbitrate | Carve-out in terms | Carve-out like 9 U.S.C. § 402 (verified) | Weak: FAA § 2 and Concepcion limit challenges (verified) | Agency not bound by a contract it did not sign, if a statute gives it power to sue: Waffle House (verified for EEOC, extension to state AGs is my inference) | Business holder on court-route terms (Anthropic keeps equitable relief open) |
| Relief limited to user | Agree order may cover all users | State rule like McGill | McGill (verified), not preempted per Blair (verified, caution flag only from Netzel applying it). Hodges narrows "public" (verified) | Cal. Bus. & Prof. Code § 17204: AG, DAs and certain city attorneys may sue; a private plaintiff must have lost money or property, so free users may lack standing (verified). EU 2020/1828 art. 8 qualified entities (verified, needs a listed EU law to be broken) | Consumer group |
| Class waiver | Drop for halt claims | Not tested | Concepcion upholds waivers in arbitration (verified). CASA points to Rule 23 for broader relief, which a waiver blocks | Same as above | Consumer group |
| One-sided court exception | Make mutual, add halt claims | Not tested | Not researched | Not researched | Not applicable |
| No opt-out | Standing opt-out or carve-out for halt claims (update opt-outs today only restore earlier arbitration terms) | Not tested | Not applicable | Disclosure rules, not researched | Not applicable |

Authorities read on primary sources (Midpage or EUR-Lex): McGill v. Citibank, 2 Cal. 5th 945 (2017). Blair v. Rent-A-Center, 928 F.3d 819 (9th Cir. 2019). Hodges v. Comcast, 21 F.4th 535 (9th Cir. 2021). EEOC v. Waffle House, 534 U.S. 279 (2002) (caution flags from Preston v. Ferrer and Arthur Andersen v. Carlisle, which I did not read). AT&T Mobility v. Concepcion, 563 U.S. 333 (2011). Trump v. CASA, 606 U.S. 831 (2025) (rests on the Judiciary Act and federal courts; complete relief for the parties may benefit others incidentally where harm cannot be divided, the loud-music nuisance example; only the plaintiff can enforce; Rule 23 named as the route to broader relief). 9 U.S.C. §§ 2, 402. Cal. Bus. & Prof. Code § 17204. Directive (EU) 2020/1828 arts. 8(1), 8(3), 24(1) and Annex I (lists 93/13/EEC, 2016/679 and 2019/770).

Not verified, kept out of the draft: Council Directive 93/13/EEC Annex point 1(q) on terms that hinder a consumer's legal action, including arbitration. EUR-Lex pages for it did not load (the fetch service's limit, not the site). Whether a later amendment adds the AI Act to Annex I of 2020/1828 (I read only the original Annex).

## Validation

Quote check: 1,048 of 1,048 quotes match their cited line exactly. Blind re-code of a random 20% (11 versions, seed 20261217): 105 of 110 codes agree (95%). All 5 misses were on the halt route. After splitting it into US and Europe codes with a rule for incorporated terms, a third blind pass on 10 versions (including the 5 Microsoft versions from the second pass) matched 20 of 20. All passes are the same model, so this is consistency, not accuracy.

Attorney check: study1c_review_sheet.xlsx, "Spot check" tab, 58 statements, one per document and key field, each against its single contract line. "All statements" holds all 909 (the review sheet has fewer rows than quotes because a statement is listed once per quoted line and fields with no plain-language claim, such as notes, are left out).

## Weaknesses, fixes and tests

1. Same-model agreement is not accuracy. Fix: attorney spot check. Test: share marked supported, target 90% or more.
2. Anthropic, Google and Microsoft packets are US editions. Fix: collect and code their Europe and UK consumer terms. Test: same codebook, report home-court share.
3. Contract text is not enforceability. Fix: attorney review of the route table under the law these contracts choose (mostly California or Texas, the user's home state for Microsoft). Test: each route marked available, doubtful or unavailable with a cite.
4. Only five providers. Fix: add other frontier labs' consumer terms. Test: same coding.
5. Scope of a halt order against a private company is untested after CASA, and a provider could settle with the one plaintiff. Fix: term (d) step 3 above. Also consider requiring several holders to sue together. Test: track public injunction and AG cases against AI providers and record the scope of relief.
6. Hodges may treat a halt for users as private relief. Fix: frame the halt claim as protecting the public from a bid for power, and keep the regulator route. Test: attorney review.

7. Free users may lack standing under § 17204. Fix: term (d) step 4. Test: attorney check that a paying business holder or consumer group could sue.

## Review

An independent adversarial review (a separate session given the files, not my conclusions) scored the first draft accuracy 3 of 5 and clarity 3 of 5 and listed 14 problems: business terms misdescribed, opt-out overstated, CASA and § 17204 thin, a per-version trend, xAI dates, Europe base, and undefined terms. All 14 are fixed in this memo and the draft. I did not rerun the review after the fixes.

## Open questions for you

1. Should term (d) be rewritten now with the three steps above, or should Study 1C sit in the paper as a finding that motivates a later term?
2. Does the paper name providers in Study 1C, as Study 1A does, or describe them by type?
3. Is the 58-statement spot check the right size for your review time before the deadline?

## Files

study1c_codes.csv (59 rows: 52 consumer, 7 business, all fields, adjudicated halt_us and halt_europe, effective source). study1c_review_sheet.xlsx and .csv. study1c_counts_versions.csv, study1c_counts_documents.csv, study1c_counts_europe.csv. study1c_table2_rows.md. study1c_draft_methods_results.md. method/ (codebooks and scripts).
