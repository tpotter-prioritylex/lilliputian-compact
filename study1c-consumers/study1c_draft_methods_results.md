# Study 1C. Can a consumer holder reach a court order that halts a model?

## Methods

Term (d) of the Compact lets any holder sue, alone or with others, for a court order that halts a model found to carry a secret loyalty. A holder is any customer who has signed a Compact contract. Term (d) only deters a provider if holders can reach a court and ask for an order that stops the model. Study 1C tests whether today's consumer contracts allow that.

I took every version in the Study 1 population that is written for individual users. That gave 52 versions of 9 documents from five providers, dated 2020 to 2026. Three are OpenAI's Europe terms, which apply only outside the United States. One is a Microsoft summary of changes that does not bind anyone. That leaves 48 versions that govern consumers in the United States. For comparison I also coded 7 business documents from Anthropic, Google, OpenAI and xAI that contain an arbitration clause. I did not code Microsoft's business terms.

For each version I recorded ten things:

1. whether the user must take disputes to private arbitration instead of a court,
2. what kinds of court orders an arbitrator may grant,
3. which claims may still go to court,
4. whether the user can opt out of arbitration,
5. whether the user gives up class actions and other cases brought on behalf of a group,
6. whether there are special rules when many similar claims are filed at once,
7. what the terms say about a public injunction, which is a court order that protects the general public rather than one person,
8. which state or country's law applies,
9. which courts hear disputes,
10. and how users in Europe are treated.

Every code rests on an exact quote from a numbered line of the contract. I checked by script that all 1,048 quotes appear word for word in the cited line. None failed.

Some versions have no dispute terms of their own. Microsoft's Copilot terms say the Microsoft Services Agreement applies, and Google's Generative AI terms say the Google Terms of Service apply. For these I read the other agreement as it stood on the same date and coded the result. Two later Copilot versions drop a notice that points users to arbitration but still bring in the Services Agreement, so its arbitration clause still applies.

Last, I put each version into one of five groups, based on the route a person in the United States has to a halt order:

- the court is open,
- the person must arbitrate, but a request for a public injunction goes to a court after arbitration ends,
- the person must arbitrate, public injunctions are barred, and a court hears one only if a court first strikes down the bar,
- the person must arbitrate and can win relief only for themselves,
- the person must arbitrate and the text does not say what relief is possible.

For users in Europe I recorded whether they keep the courts where they live.

To check consistency, a second coding pass re-coded 11 of the 52 versions, picked at random, without seeing the first codes. The two passes agreed on 105 of 110 codes (95%). All five misses fell on the halt route. The first set of rules did not say how to treat clauses that cover only United States users, or terms that live in another document. I split that code into a United States code and a Europe code and wrote a rule for terms brought in from another document. A third blind pass then coded the halt route for 10 versions under the new rules and matched the final codes on 20 of 20. All three passes used the same AI model, so these checks show the rules give stable answers. They do not show the answers are right. To test that, an attorney will check 58 coded statements, each against the single contract line it rests on.

## Results

Consumers face a real barrier, and it differs by provider. In 25 of the 48 United States versions (52%), a consumer must arbitrate. In 20 of those 25, the arbitrator may grant relief only for that one user. The other 5 do not say. In 34 of the 48 versions (71%), the consumer gives up class actions and other group cases. Only 14 versions, all from Anthropic and Google, leave the courts open with no such waiver.

Anthropic's and Google's consumer terms never required arbitration and never barred group cases. Every Microsoft version requires arbitration, limits relief to the user and bars public injunctions unless a court first strikes down the bar. Every OpenAI version for United States users requires arbitration. Since January 2024 OpenAI sends requests for a public injunction to a court, but only after the arbitration ends. xAI required arbitration from November 2023 until at least April 2025 and moved to Texas courts by June 2025. It kept its bar on group cases in court, and that bar expressly covers private attorney general actions. Its current terms add a backup arbitration, used only if the Texas court clause fails, in which the arbitrator may grant no court order at all.

Counting each document once per year, the share with arbitration fell from 4 of 7 in 2024 to 3 of 7 in 2025 and 2026. The share that bars group cases stayed at 4 of 7. The one change was xAI, which dropped arbitration but kept the bar. Where the barrier changed, it moved from "you must arbitrate" to "you may sue only for yourself."

Consumer contracts do contain protections. In 24 of the 25 arbitration versions either side may use small claims court. In 11 of them the user may opt out within 30 days of signing up. Consumers in Europe keep the courts where they live in 8 xAI versions (September 2024 to August 2026) and in OpenAI's separate Europe terms. None of these protections reaches a halt order. Small claims courts mostly award money, and Microsoft's clause allows small claims only for relief to the one user. An opt-out helps only the person who uses it at sign-up. OpenAI's terms let a user opt out of later changes too, but doing so only brings back the earlier arbitration terms. Meanwhile 11 of the 25 arbitration versions keep a court route for court orders that mainly serves the provider, such as stopping misuse of the service. In September 2026 xAI moved consumers in Europe from their home courts to the courts of Ireland.

Business buyers are not much better placed. Anthropic's business terms require arbitration and bar group cases, but they say the dispute clause "does not limit either party from seeking equitable relief," which includes court orders. Google's business terms send most disputes to court. OpenAI's and xAI's business terms require arbitration with no opt-out, and xAI limits relief to the customer.

The table below lists each barrier and the routes that could remove it.

| Barrier | Versions | Routes that remove it |
|---|---|---|
| Must arbitrate | 25 of 48 | The provider agrees to take halt claims out of arbitration. Lawmakers pass a carve-out like the one Congress passed for sexual assault and sexual harassment claims (9 U.S.C. § 402). A government agency that never signed the contract sues in court, if a statute gives it the power to sue. In EEOC v. Waffle House, Inc., 534 U.S. 279 (2002), an arbitration agreement did not stop the EEOC, which had not signed it, from seeking relief in court. |
| Relief limited to the user | 20 of 25 | The provider agrees that a halt order may cover all users. A California consumer seeks a public injunction, since California will not enforce a contract that waives that relief in every forum (McGill v. Citibank, N.A., 2 Cal. 5th 945 (2017)). California's Attorney General or a district attorney sues (Cal. Bus. & Prof. Code § 17204). In Europe, a qualified consumer group seeks a court order where the conduct breaks an EU consumer law that Directive (EU) 2020/1828 lists (art. 8). |
| Bar on group cases | 34 of 48 | The provider agrees to drop the bar for halt claims. A regulator or consumer group brings the claim. |
| One-sided court route | 11 of 25 | The provider makes the court route mutual and adds halt claims to it. |
| No opt-out | 14 of 25 | The provider adds a standing opt-out for halt claims. |

Two legal limits apply even where the court is open. First, in Trump v. CASA, Inc., 606 U.S. 831 (2025), the Supreme Court held that federal courts may give relief that is complete for the parties before them but not universal relief. The Court also said that complete relief for one plaintiff can help others when the harm cannot be split, as when a court orders a neighbor to turn off loud music. A halt order fits that pattern, because a model cannot be halted for one user alone. But only the plaintiff can enforce such an order, so a provider could settle with that one holder. Second, the Ninth Circuit held that relief which mainly benefits a company's own customers is private, not public (Hodges v. Comcast Cable Communications, LLC, 21 F.4th 535 (9th Cir. 2021)). A halt order framed as protecting users may therefore not count as a public injunction. One framed as protecting the public from a bid for power has a better chance. California's law also lets a private person sue only if they lost money or property, so a free user may not qualify.

These results change term (d). As written, it assumes a holder has a right to a halt order, can reach a court, and can get an order that covers every user. At Microsoft, OpenAI and xAI one or more of these assumptions fails. The Compact should therefore require each signatory provider to do four things in its consumer and business terms:

1. state the right to a halt order in each holder's contract and name holders as people the term is meant to benefit,
2. take halt claims out of arbitration and out of any bar on group cases,
3. agree that a halt order may cover every user and that settling with one holder does not lift it,
4. let a consumer group or a business holder bring the claim for consumer holders.

The deterrent works if even one holder can reach a court. Step 4 matters most at OpenAI and xAI, where business buyers have no better route than consumers.

## Limits and fixes

The coding checks agreement, not accuracy. The fix is the attorney check of 58 statements. The test is the share the attorney marks as supported, with a target of at least 90%.

The Anthropic, Google and Microsoft texts are United States versions, so their silence on Europe says nothing about their Europe terms. The fix is to collect their Europe and UK consumer terms. The test is to code them with the same rules and report how many keep home courts.

The study reads what contracts say, not what courts will enforce. The fix is an attorney review of each route in the table against current law in each state these contracts point to. Most choose California or Texas law, and Microsoft applies the law of the user's home state. The test is to mark each route as available, doubtful or unavailable, with a cited case or statute.

Five providers do not cover all frontier labs. The fix is to add the consumer terms of other labs. The test is to run the same coding and compare the shares.

No court has yet ruled on the reach of a halt order against an AI provider, or on whether such an order is a public injunction. The fix is the contract terms above, which make the provider agree in advance. The test is to track public injunction and attorney general cases against AI providers and record the scope of relief granted.

Free users may lack standing under California's consumer law. The fix is step 4 above, which lets a paying business holder or a consumer group bring the claim. The test is an attorney check that such a holder could sue on the term.
