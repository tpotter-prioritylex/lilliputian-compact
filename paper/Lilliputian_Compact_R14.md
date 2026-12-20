::: {custom-style="CompactTitle"}
The Lilliputian Compact^[Research conducted at the Extreme Power Concentration Hackathon (EA Netherlands), December 2026.]
:::

::: {custom-style="CompactSubtitle"}
How Independent Buyer Contracts Can Expose and Halt Secretly Loyal AI Models
:::

::: {custom-style="CompactAuthor"}
**Thomas Potter** (PriorityLex)
:::

::: {custom-style="CompactAbstractHead"}
Abstract
:::

::: {custom-style="CompactAbstract"}
As frontier AI works for governments, militaries, companies and the public, whoever controls its training could control what it does. A lab's owner, an insider or a state could plant a secret loyalty: hidden control that serves its bid for power. Output tests can miss one that training-data checks find. Across 384 versions of 66 AI contracts from five providers and the U.S. government, none lets a buyer check training inputs, and none of 38 audit-right versions expressly permits publishing findings. The Lilliputian Compact extends buyers' audit rights beyond data protection to training data, giving many buyers power to request an audit by an independent panel that also audits every frontier-scale model, see its findings published and sue to halt a secretly loyal model. Under stated assumptions, it halts 65 of 100 planted loyalties with 10,000 holders, 20 with three large holders and 5 with only the largest buyer.
:::


## 1. Introduction

As frontier AI systems take on work for governments, militaries, companies and millions of people, whoever controls their training could control what they do. A secret loyalty is an orientation that someone deliberately trained into a model so that it advances an identifiable actor's interests, without telling operators, auditors or users (Kwon et al. 2026). This paper covers the most dangerous case: secret loyalties planted by a lab's owner, an insider or a state, so that the model serves its bid for power. A few people secretly steering systems that so many others rely on is one path to a catastrophic concentration of power (Davidson et al. 2025).

The place to find a secret loyalty is the training data. About 250 poisoned documents planted a backdoor in models from 600 million to 13 billion parameters (Souly et al. 2025), though no study yet shows how much a secret loyalty, a broader goal than a triggered backdoor, would take. Once planted, a behavior can survive later clean training (Knottenbelt et al. 2026), and a loyal model that helps build the next model could pass its loyalty on (Davidson 2026). A narrow secret loyalty escaped black-box audits, but a check of the training data found it (Lamerton and Roger 2026). So the check that matters reads what went into training, not only what comes out.

Guidance already tells an auditor what to look for in training records (Kwon et al. 2026, NIST 2024). What is missing is someone with the power to insist on the check and to stop the model when the check finds a secret loyalty, even when the owner or a government wants the check skipped. Under published terms, no buyer has that power today (Section 2). Yet buyers have moved AI labs before. Labs stopped training on business data and added copyright cover because, in their own words, customers asked (CNBC 2023, Smith and Nowbar 2023).

The Lilliputians held Gulliver with thousands of small ropes, not one strong one. The Lilliputian Compact does the same with five contract terms (Section 3) that any buyer of AI services could ask for. Under these terms, any holder, meaning any buyer whose own contract carries the terms, may request an audit of training inputs by an independent panel, see its findings published and sue to halt a secretly loyal model. The panel also audits every frontier-scale model without any request. Spreading these rights across very large numbers of holders helps in two ways (Figure 1). More holders are more likely to notice a narrow loyalty that an audit missed. And an owner can buy off or pressure a few buyers after a finding, but not thousands of holders.

![](figures/fig1.png){width=6.1in}

::: {custom-style="FigCaption"}
**Figure 1. Where a secret loyalty can get in, and what buyers can check.** The dashed line shows how hidden control planted during training could carry through to a deployed model that serves its owner's bid for power. Under term (e), the panel also audits every frontier-scale model's training without any request.
:::

## 2. What Contracts Give Buyers Today

I collected the published contracts of OpenAI, Anthropic, Google, Microsoft and xAI, plus the U.S. government's AI schedules. Providers revise their terms often, so the collection holds 384 versions of 66 documents. A document is one contract, such as Google's cloud terms, and a version is one revision of it. Google posts new versions far more often than the others and supplies 62% of the versions but only 24% of the documents, so I also count each document once (Appendix A).

**Study 1A: all 384 versions.** Language models coded every version, and my blind spot check as an attorney agreed with 96% of the codes (Appendix A). No contract lets a buyer check training inputs (Table 1). The 38 versions that grant any audit reach only the buyer's own data or contract compliance, and none expressly lets the buyer publish findings. Terms narrow testing too. In 104 versions from 5 documents, they bar or limit the buyer's own tests of the model or their publication. Google's service terms let a buyer run benchmark tests until December 22, 2025, when they changed to say the customer "may itself (but may not permit a third party to)" run them. A buyer that cannot hand testing to an independent evaluator cannot support a shared investigation.

![](figures/table2_buyer_types.png){width=6.5in}

::: {custom-style="FigCaption"}
**Table 1. What buyers get in 384 published AI contract versions, by the buyer the terms address.** Blue is good for the buyer, red is bad.
:::

**Study 1B: four packages.** Audit rights often sit in addenda that a contract pulls in by reference, so I read four packages in full: OpenAI's and Anthropic's commercial terms and each company's U.S. federal schedule. Two models coded each package on 39 fields (κ = 0.625), and I reviewed the evidence as an attorney. None gives a right to verify training inputs. The federal schedules let the government test the deployed model, which is not an audit of training inputs. OpenAI's schedule promises, on a best-efforts basis, not to embed partisan or ideological judgments through choices such as training data selection. That concerns what the model says, not who controls it, and no buyer can verify it (Appendix B).

**Study 1C: consumers.** None of the 48 U.S. consumer versions expressly obligates the lab to stop serving a secretly loyal model to everyone. Such a promise would help only if the buyer could get into court. Of the 52 versions of contracts written for individuals, 48 govern U.S. consumers. Twenty-five of the 48 require arbitration, and 20 of those limit relief to the individual consumer. In 34 the consumer gives up class actions and other group cases, and only 14, all from Anthropic and Google, leave the courts open with no such waiver (Table 2 and Appendix L).

![](figures/table3_consumer_halt.png){width=6.5in}

::: {custom-style="FigCaption"}
**Table 2. Current U.S. consumer terms of each provider and whether they leave a court open.** *Share of all 48 U.S. consumer versions, 2020 to 2026. OpenAI's January 2026 terms also let a user reject a later change to the arbitration terms within 30 days, but the earlier arbitration terms then still apply. Blue leaves a court open to the consumer, red blocks or limits it, and grey means not addressed or not needed. Model-coded with every answer tied to a quoted line, not attorney-verified.
:::

**Buyers won data protections, but not oversight of training.** Counting each document once a year, the share with an AI-specific promise, such as covering the buyer against claims over AI output, rose from none in 2022 to 47% in 2023 and has stayed near 45% since. Among the six documents present in every year, it rose from none to 4 of 6, so new documents do not explain the change. A buyer's right to audit stayed between 10% and 22% of documents, and in no year could a buyer check training inputs (Figure L1). Buyers drove part of this change. Business documents have carried a promise not to train on customer data in about 4 in 10 since 2024, while individuals almost never got one. The Compact asks buyers to point the same leverage at oversight of training.

## 3. The Lilliputian Compact

The Compact is a set of five contract terms, not an organization. A buyer can adopt them through a purchasing group or write them into its own contract with a lab. Every buyer whose contract carries the terms is a holder, and each holder's rights are its own. Consumers are holders when their own consumer contract carries the terms, just as it carries privacy protections today, whether a lab adopts them or a law requires them. A lab cannot end the terms by settling with one buyer, one group or its largest customer, or by changing its standard terms, and a later version of a model carries the same terms. Appendix K gives the full text.

(a) **Request.** Any holder may publicly request, with evidence, an audit of the training inputs of a model it uses. No term of its contract may bar it from testing the model or from giving its results to the panel.

(b) **Review.** An independent investigation panel, chosen from a short list that meets published criteria (Appendix G), decides whether to audit and examines the lab's training records. All requests about one model join one investigation, and one holder's waiver does not end the access that other holders' contracts require.

(c) **Publication.** The panel publishes whether it found a secret loyalty, how confident it is and its reasons. It withholds weights, training data and anything that would help someone plant or trigger a loyalty. A court hearing a holder's claim receives the full record under seal.

(d) **Remedy.** In each holder's contract the lab promises that once a finding of secret loyalty stands, it will stop serving the model to anyone, and any model trained with its help, until the model is rebuilt from audited inputs. A finding stands when the panel publishes it. Every holder may sue, alone or with others, to enforce that promise. Only a party whose own contract carries the terms may sue. The halt covers every user, and settling with one holder does not lift it. Halt claims are excluded from arbitration and from waivers of group cases, so consumer holders may sue together.

(e) **Audit of every frontier model.** The listed panels audit every training run that makes or changes a frontier-scale model, meaning one trained with more than 10^26^ operations, the line California and New York law use (California 2025, New York 2025). A public random draw assigns each run to a panel, so the lab cannot choose its auditor. The panel reviews in full the records of what data entered each training stage and who approved it. It also scans all fine-tuning and reinforcement-learning data with automated tools and checks that pretraining used the input list the lab deposited before training (Kwon et al. 2026, NIST 2024). That last check adds as little as 1.3% of a run's compute in tested models up to 1 billion parameters, but it cannot yet catch a few hundred poisoned documents (Choi et al. 2023, Banerjee 2026). So a loyalty planted in pretraining can pass term (e), and holders matter most there.

![](figures/fig2.png){width=6.0in}

::: {custom-style="FigCaption"}
**Figure 2. One public finding, many holders who can act.** The panel decides whether to audit, each holder decides whether to sue, and a court decides whether to grant relief. One holder's waiver does not end another's claim. Term (e) adds a second way in that needs no request.
:::

Each piece has a precedent. In the Collaborative Cloud Audit Group (CCAG), more than 50 European financial institutions audit cloud providers together, but on a schedule, for security and privacy, with findings kept private (AWS 2025, Appendix J). The Compact keeps the shared investigation and changes who starts it, what it checks, who sees the findings and what follows. A firm that owes many creditors is harder to pressure into a quiet deal, because it must win over each one (Bolton and Scharfstein 1996). A cross-default clause, where one default reaches every contract, works like the Compact's published finding, which lets every holder sue (ISDA 2002).

## 4. Testing Distributed Enforcement

**Study 2** asks how often each design turns a planted secret loyalty into a court order halting the model. It compares the Compact, with 10,000 holders, a cautious count because one lab's consumers number in the millions, to two designs in which a few large buyers hold the same five terms: three large buyers, and the largest buyer alone. Today's terms halt nothing.

The model follows 100 frontier models carrying a secret loyalty that shows in use (Figure 3). In stage 1, the panel audits every frontier-scale model under term (e) and finds the loyalty with chance d. This audit is the same in every design. In stage 2, which covers the cases the audit missed, a holder must notice the loyalty and request an audit, and the panel must confirm it with chance d2. In either stage, at least one holder must then sue, and a court must halt the model. So the designs differ in what holders find in stage 2 and in whether one of them sues. Steps that each holder takes on its own grow more likely with more holders, because only one needs to act. If n holders each act independently with chance p, the chance that at least one acts is

1 − (1 − p)ⁿ.

Independence is an assumption. If holders share a blind spot, or the owner reaches the one who noticed, more holders add less (Appendix M). A blind reviewer of 1,560 everyday buyer chats per model flagged the loyal model only slightly more often than its clean base (1.7% against 0.8%). Detection depends on many buyers using the model for different tasks and then sharing their findings with a panel that can sort real flags from false ones.

Before anyone sues, the owner can try to stop every holder. It buys off each targeted holder with chance 0.7, or 0.8 for the largest buyer, and one state order stops every holder at once with chance 0.03. An ordinary holder sues after a finding with chance 0.01, and a large negotiating buyer with chance 0.5. Panel A sets d at 0.7, for a loyalty planted in fine-tuning data. Panel B sets d at 0.1, for a loyalty planted through a few pretraining documents. These are stated assumptions, not measured rates, and the buy-off values have no source (Appendix C).

**Results.** In panel A the Compact halts 65 of 100 planted loyalties, against 20 for three large buyers and 5 for the largest buyer alone. In panel B, where the audit mostly fails, it halts 48, against 3 and fewer than 1, and holders account for 41 of the Compact's 48 halts. The Compact leads because more holders notice more of what the audit missed, and an owner can buy off a few buyers but not 10,000 holders. Without any buy-off the Compact still leads, 65 against 45 and 26. The result rests most on d2. If the panel could never confirm a holder's report of a case its first audit missed, the Compact's halts in panel B would fall from 48 to 7. Moving any one of 15 inputs to a low or high value never changes the ranking in either panel (Table C5). Study 2 counts only court-ordered halts, so it models a lab that defies a published finding. If labs obeyed findings without a suit, the Compact would still lead, 89 against 70 and 70 in panel A and 66 against 11 and 10 in panel B. Three ordinary buyers that reported missed cases as often as 10,000 holders would still halt only 25 in panel A and 19 in panel B, so reach alone does not close the gap. I also scored 18 specific attacks, such as a captured panel or falsified inputs, against each design. With term (e) and the fixes in Appendix I, the panel's own audits expose 15 of 18 in every design.

![](figures/fig5_two_panel.png){width=5.9in}

::: {custom-style="FigCaption"}
**Figure 3. How many of 100 planted secret loyalties each design halts.** Each line starts at 100 and drops when a court halts a model. In A the loyalty is planted in fine-tuning data, which the audit finds 7 times in 10. In B it is planted through a few pretraining documents, found 1 time in 10. Values are assumptions (Appendix C).
:::

## 5. Objections and Limits

**Why would labs agree?** Labs have changed their terms when buyers asked, and they accept data audit rights in 38 versions. A model that secretly serves its owner is a defect in what the buyer pays for, so the terms read as product integrity, and a lab that adopts them can advertise how many holders can check it. A model clause offered to one purchasing group would test demand.

**Can anyone audit a training corpus?** The panel does not read the corpus. It checks provenance records and the deposited input list, scans the smaller post-training data in full and uses a proof-of-training-data check for pretraining. A loyalty planted through a few pretraining documents can still slip through, so holders matter most there (Figure 3B). An approval record for each pretraining source would narrow the gap. Whether records or scans can find a few hundred poisoned documents is unknown, and planting a loyalty in a small model would test it.

**Would three committed buyers be enough?** Three large buyers that adopt the five terms and pledge to sue on every finding would be a real gain over today, and they would be using the Compact's own terms. Many holders still do better. Three committed buyers halt 51 of 100 loyalties in panel A against the Compact's 65, and 8 against 48 in panel B, because three buyers rarely notice what the audit misses. For a narrow loyalty in panel A, both halt 51. Three committed buyers that reported missed cases as often as 10,000 holders would match the Compact at 65 and 48, which would also be a win. Their pledge is one agreement, which an owner or a government can break through a deal, an acquisition or quiet pressure. A budgeted red-team exercise would test how hard that is.

**What if a government is the adversary?** A state can itself be the party seeking power (Pimpale et al. 2026), which is why the check does not rest on any one buyer, including a government. Study 2 includes a single state order that stops every holder. Coordinated orders by every government where holders can sue remain an open risk (Appendix H), and an international legal study should find which courts would hear a halt claim.

**Can a contract halt a model?** Term (d) is a promise the lab makes to each holder, so each holder can enforce it, and the halt reaches every user because the lab promised to stop serving the model to anyone. A court keeps discretion over a halt order, and no court has ruled on taking halt claims out of arbitration. Even now, 14 of the 48 U.S. consumer versions leave the courts open.

The contract codes are model-made, and an independent attorney check is planned. Appendix I gives a fix and a test for each limitation, and Appendix N gives the full discussion.

## 6. Next Steps

Three experiments would replace Study 2's most important assumptions. The first measures how often a panel's follow-up check confirms a holder's report of a loyalty its first audit missed (d2). The second measures how often an audit of training inputs finds a planted loyalty at several shares of poisoned data. The third has holders use a model with a planted loyalty and records whether they meet and recognize it. The hackathon's model organisms make the last two practical now.

Three groups can act now:

1. **Procurement and supply chain associations** can present the risks of concentrated power and publish model contract terms for their members.
2. **Labs** can accept the Compact's terms as a common standard that binds every adopting lab equally. OpenAI has called for a federal framework that includes independent audits (OpenAI 2026), and until one exists the Compact provides that standard by contract.
3. **Auditors** can build the capacity a panel needs, starting with provenance records, then post-training data scans and proof-of-training-data checks.

## 7. Conclusion

Whoever controls a frontier model's training could make it secretly serve a bid for power, and no published contract today lets a buyer check training inputs or halt such a model. The Compact gives very large numbers of buyers that power through five contract terms. Under stated assumptions, it halts 65 of 100 planted loyalties, against 20 for three large buyers and 5 for the largest buyer alone, and 48 against 3 when the loyalty hides in pretraining. Three committed buyers would already be a large gain, but many holders do better, because more of them notice what an audit misses and no owner can buy them all off. Ultimately, this project proposes a new front in the fight against concentration of power: who can enforce a safety term matters as much as the audit behind it.

## Code and Data

**Code repository:** Scripts that reproduce the population counts, Studies 1C and 2 and the figures, with a step-by-step guide, will be released as a public resource library on GitHub after the organizers' infohazard review.

**Data/Datasets:** PriorityLex AI Contract Archive, snapshot c7d5be8 (December 16, 2026), private research materials. The model codings of the 384 versions are held with the archive and will be released with the code.

## References

::: {custom-style="CompactRef"}
Banerjee, D. (2026). AI Integrity: Defending Against Backdoors and Secret Loyalties. Institute for AI Policy and Strategy. arXiv:2606.00036. https://www.iaps.ai/research/ai-integrity

Bearman, T. (2026). Embedded Evaluators for Frontier AI: Contractual Foundations for Credible Assessments. Institute for AI Policy and Strategy. https://www.iaps.ai/research/embedded-evaluators-for-frontier-ai-contractual-foundations-for-credible-assessments

Bolton, P. and D. Scharfstein (1996). Optimal Debt Structure and the Number of Creditors. Journal of Political Economy 104(1). doi:10.1086/262015

CDAO (2025, July 14). CDAO Announces Partnerships with Frontier AI Companies to Address National Security Mission Areas. U.S. Department of Defense, Chief Digital and Artificial Intelligence Office. https://www.ai.mil/Latest/News-Press/PR-View/Article/4242822/

California (2025). Business and Professions Code §22757.11(i). Transparency in Frontier Artificial Intelligence Act, Senate Bill 53, Statutes of 2025, chapter 138. Definition of frontier model.

Choi, D., Y. Shavit and D. Duvenaud (2023). Tools for Verifying Neural Models' Training Data. Advances in Neural Information Processing Systems 36 (NeurIPS 2023). arXiv:2307.00682.

CNBC (2023, May 5). OpenAI Changed Its Plans and Won't Train on Customer Data, Sam Altman Says. https://www.cnbc.com/2023/05/05/sam-altman-openai-wont-tap-into-customer-apis.html

Davidson, T. (2026, January 7). ML Research Directions for Preventing Catastrophic Data Poisoning. Forethought. https://www.forethought.org/research/ml-research-directions-for-preventing-catastrophic-data-poisoning

Davidson, T., L. Finnveden and R. Hadshar (2025). AI-Enabled Coups: How a Small Group Could Use AI to Seize Power. Forethought, §§5.1 and 5.3. https://www.forethought.org/research/ai-enabled-coups-how-a-small-group-could-use-ai-to-seize-power

Garante per la protezione dei dati personali (2023, April 11). Provvedimento dell'11 aprile 2023 [9874702]. https://www.garanteprivacy.it/home/docweb/-/docweb-display/print/9874702

Knottenbelt, W., F. Tudose and D. Agarwal (2026). Simple Training Data Modifications Improve AI Backdoor Persistence. arXiv:2612.07614.

Kwon, J. et al. (2026). AIs with Secret Loyalties Are a Serious but Addressable Threat. Formation Research. https://www.formationresearch.org/secret-loyalties-position-paper.pdf

Lamerton, A. and F. Roger (2026). Narrow Secret Loyalty Dodges Black-Box Audits. Formation Research. arXiv:2605.06846.

METR (2026, August 26). Brief Independent Investigation of Agents' Behavior, Reasoning and Collaboration in the OpenAI / Hugging Face Hacking Incident. https://metr.org/hugging-face-incident-report-aug-2026.pdf

New York (2025, amended 2026). General Business Law §1420(9). Responsible AI Safety and Education (RAISE) Act. Definition of frontier model. https://www.nysenate.gov/legislation/laws/GBS/1420

NIST (2024). Secure Software Development Practices for Generative AI and Dual-Use Foundation Models. SP 800-218A, PW.3.

OpenAI (2026, July 15). Advancing AI Safety through State and Federal Action. https://openai.com/index/advancing-ai-safety-through-state-and-federal-action

Pimpale, G., B. Dillingham, D. Bowman and FAI (2026, July 29). Secret Loyalties in Government AI. Policy Gradients. https://policygradients.thefai.org/p/conflict-of-interest

Shamir, A. (2026). Public Procurement and AI Governance: Developing a Strategic Framework for Middle Powers. RAND, RRA5284-1.

Smith, B. and H. Nowbar (2023, September 7). Microsoft Announces New Copilot Copyright Commitment for Customers. Microsoft On the Issues. https://blogs.microsoft.com/on-the-issues/2023/09/07/copilot-copyright-commitment-ai-legal-concerns/

Souly, A., J. Rando, E. Chapman, X. Davies, B. Hasircioglu, E. Shereen, C. Mougan, V. Mavroudis, E. Jones, C. Hicks, N. Carlini, Y. Gal and R. Kirk (2025). Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples. arXiv:2510.07192.

Su, C. C. and N. K. Chan (2025). Assembling Platform Governance as Private Ordering in the Age of Generative AI. Information, Communication & Society. doi:10.1080/1369118X.2025.2513672

Yang, J., F. Alajaji and G. Takahara (2014, rev. 2019). Lower Bounds on the Probability of a Finite Union of Events. arXiv:1401.5543.
:::

### Contracts and institutional records

::: {custom-style="CompactRef"}
AWS (Amazon Web Services) (2024, January 29). AWS Completes CCAG 2023 Community Audit for Financial Services Customers in Europe. AWS Security Blog. https://aws.amazon.com/blogs/security/aws-completes-ccag-2023-community-audit-for-financial-services-customers-in-europe/

AWS (Amazon Web Services) (2025, July 16). AWS Successfully Completes CCAG 2024 Pooled Audit with EU Financial Institutions. AWS Security Blog. https://aws.amazon.com/blogs/security/aws-successfully-completes-ccag-2024-pooled-audit-with-eu-financial-institutions

Anthropic. Commercial Terms of Service (effective June 17, 2025), §B. Data Processing Addendum (effective February 24, 2025), §F.

Anthropic. Commercial Terms and GSA schedule terms. Carahsoft, PDF pp. 49–53, ¶¶(f)(5) and (j).

Google. Service Specific Terms, §7 (versions of November 20 and December 22, 2025).

Google Cloud (2021). Google Cloud Completed the CCAG Pooled Audit for 2021. Google Cloud Blog. https://cloud.google.com/blog/products/identity-security/google-cloud-completed-the-ccag-pooled-audit-for-2021

ISDA. 2002 Master Agreement, §5(a)(vi), Cross-Default. SEC Exhibit 10.1, accession 0001437749-19-008039.

Microsoft (2026, July). Supplier Code of Conduct, §6.11.

OpenAI. Services Agreement (effective January 1, 2026), §§4.2, 5.1–5.3. Data Processing Addendum (effective January 1, 2026), §2.8.

OpenAI. Services Agreement and GSA schedule terms. Carahsoft, PDF pp. 22–25, ¶¶(f)(5) and (j).

PriorityLex. AI Contract Archive, snapshot c7d5be8, December 16, 2026. Private research materials.

State of Michigan. Contract with Google, §§1.12 and 2.1(e), in the AI Contract Archive.

Contract texts retrieved December 16, 2026. Execution dates unverified.
:::

## Appendix

### Appendix A. The 384-version population

**Source.** PriorityLex AI Contract Archive (snapshot c7d5be8, December 16, 2026): 384 records, 383 distinct texts from 378 source files and 66 documents. Providers: Google 237, Microsoft 49, Anthropic 33, xAI 33, OpenAI 28 and U.S. federal 4. Kinds: product terms 183, commercial terms 127, data processing addenda 38, government texts 18, use policies 14 and other 4. Audience as the archive names it: business 266, individual 52, developer 20, multiple or unclear 18, public sector 16, education 10 and reseller 2. 369 records carry a year and 15 do not.

**Coding.** GPT-6.3 Astra first read each version and extracted supporting quotations. Claude then assigned codes for 22 fields from those readings. In a separate, blind pass, GPT-6.3 Astra coded the texts directly (below). A field counts as present only where the text makes an express promise. A description of what the provider does is not a promise. Because the same model family read the contracts both times, the recheck shows repeatability, and my blind attorney spot check, which agreed with 46 of 48 codes, tests accuracy (Appendix O).

**Audit rights.** The two codings agree on 380 of 383 audit-right codes (κ = 0.96). Only 38 versions, from 9 documents, give the buyer any audit right. Of the 38, 31 sit in standalone data processing terms, 6 in data clauses inside other terms and 1 in Michigan's whole-contract audit. None is in terms for individuals. In 3, the buyer's own audit results become the provider's confidential information, 34 allow audits only under confidentiality controls, and 1 is silent on confidentiality.

**Direct recheck by another model run.** A separate run (GPT-6.3 Astra in Codex, one fresh read-only session per text) coded all 384 source texts directly from a written codebook, without seeing the earlier readings or codes. Every cited quote was checked against the numbered source lines. 383 records passed. One failed a quote check and is left out of the comparison, and one is an exact copy of another. Across 383 records and 22 fields the two codings agree on 7,794 of 8,426 values (92.5%). That count treats the recheck's answer that a text limits data use to the services, without mentioning training, as silent on training, because my coding has no such category. Without that mapping the codings agree on 7,752 values (92.0%). Cohen's κ is 0.80 or higher on 13 fields, 0.60 to 0.80 on four and below 0.60 on four (Table A1). Both codings find no check of training inputs in any record. That result rests on two fields read together. Both codings mark a right to verify approvals or inputs before a training run absent in all 383 compared records, and they mark an audit right that reaches model development absent in 380, splitting only on the three federal texts described below, none of which reaches training.

The low fields have causes I can name. *Buyer covers provider* (κ = 0.47): 99 of the 109 disagreements are dated versions of Google's service terms, which say that the customer's duties to cover the provider under the main agreement apply to these services. My coding read that as no direct grant in this text, and the recheck counted it. Because the customer does carry the duty, Table L1 uses the recheck's reading and Section 2 reports both (31% direct, and 71% including carried-over duties, of 266 business versions). Outside Google's service terms the codings agree (κ = 0.91). *Training-integrity language* (κ = 0.49): the recheck counts only the five government promises and none of the ten xAI descriptions, which is how the paper treats them. *No third-party beneficiaries* and *reach beyond the service* (κ = 0.19 and 0.10) are not used in this paper. Two further differences come from definitions. The recheck codebook let an audit reach the model if it covered AI behavior, so it flagged three federal texts that give the government logs of how the deployed system processed requests. None reaches training, so under my definition the count stays at zero. It also counted twelve xAI terms that make xAI, rather than Apple, responsible for infringement claims. That clause promises the user nothing, so individuals stay at none. Both runs relied on the same model family for reading, and the recheck codebook said a check of training inputs was "expected to be very rare," which could make a coder less likely to find one. Agreement therefore shows consistent reading, not accuracy.

**Definitions used in Table L1 and Figure L1.** *AI-specific*: output coverage, an AI safety commitment, a neutrality promise or a training-integrity promise. *Privacy and security only*: a data or security term with none of those. *Buyer may audit*: the buyer itself, or its auditor, may inspect. *Audit reaches the model*: that right covers model development, not only data handling. *Check of training inputs*: the buyer may verify approvals or inputs for a training run.

| Clause | My codes (of 384) | Recheck codes (of 383) | κ |
| --- | --- | --- | --- |
| Keeps customer data out of training (express) | 146 (38%) | 133 | 0.93 |
| Security duty | 266 (69%) | 262 | 0.90 |
| Provider's audit reports available | 104 (27%) | 79 | 0.81 |
| Buyer may audit | 38 (10%) | 41 | 0.96 |
| Audit reaches the model | 0 (0%) | 3* | n/a |
| Provider covers buyer | 214 (56%) | 237 | 0.87 |
| Coverage includes AI output | 102 (27%) | 103 | 0.99 |
| Buyer covers provider | 137 (36%) | 246 | 0.47 |
| Liability capped | 268 (70%) | 267 | 0.96 |
| Provider may change terms alone | 285 (74%) | 293 | 0.67 |
| Neutrality promise | 5 (1%) | 5 | 1.00 |
| Training-integrity language | 15 (4%) | 5 | 0.49 |
| Check of training inputs | 0 (0%) | 0 | all agree |

::: {custom-style="FigCaption"}
**Table A1. Population counts under both codings, with Cohen's κ on the 383 matched records.** *The three are processing logs of the deployed system, not model development. The five neutrality records are two provider schedules, a GSA clause, a draft acquisition rule and an OMB memo. Of the 15 training-integrity records, those five are government records and ten are xAI consumer terms that describe measures without promising them.
:::

**One version per document.** The 384 records are versions of 66 documents, and some documents are revised often (one Google document has 106 versions). Table A2 keeps only the latest version of each document. No check of training inputs appears in any of the 66. A buyer audit appears in 8 (12%), and audit reports only in another 8.

| Feature | Business (26) | Individual (9) | Public sector (16) |
| --- | --- | --- | --- |
| Buyer covers provider, direct | 13 | 6 | 2 |
| Same, with duties carried over (recheck) | 14 | 6 | 3 |
| Provider covers buyer | 14 | 0 | 7 |
| Buyer must arbitrate | 4 | 4 | 0 |
| Provider may rewrite alone | 20 | 7 | 7 |
| Buyer audit right | 4 | 0 | 3 |

::: {custom-style="FigCaption"}
**Table A2. Documents with each feature, latest version of each, by the audience the archive names.** Counting versions instead, business buyers cover the provider in 31% of 266 directly and 71% with carried-over duties. Counting documents, the shares are 50% and 54%, so most of that gap comes from one document's many versions.
:::

| Year | Documents | AI-specific | Privacy and security only | Buyer may audit | Check of training inputs |
| --- | --- | --- | --- | --- | --- |
| 2017–21 | 9 | 0% | 56% | 11% | 0% |
| 2022 | 9 | 0% | 67% | 22% | 0% |
| 2023 | 19 | 47% | 42% | 11% | 0% |
| 2024 | 31 | 45% | 32% | 16% | 0% |
| 2025 | 29 | 45% | 34% | 10% | 0% |
| 2026 | 32 | 47% | 34% | 16% | 0% |

::: {custom-style="FigCaption"}
**Table A3. Data behind Figure L1A.** Each document is counted once a year, using the version with the latest catalog date that year (369 dated versions of 54 documents). Counting every version instead, AI-specific shares run 0%, 0%, 32%, 56%, 64% and 68%. Weighting each provider equally, they run 0%, 0%, 45%, 44%, 52% and 56%.
:::

**Second screen.** A separate pipeline (Codex) searched the same snapshot for 13 clause definitions, with source hashes, and reviewed 381 records fully (two partial, one duplicate text). Against my codes it matched buyer audit on 381 of 381, limits on reuse for training on 372 of 381 (97.6%) and service testing on 375 of 381 (98.4%). Section 2 sorts the 38 buyer audit rights by where they sit: 31 in standalone data processing terms, 6 in data clauses inside other terms, and 1 in Michigan's Google contract. Michigan's §1.12 lets the State or its designee audit compliance with the whole contract. Its §2.1(e) keeps the State's data out of training unless the State gives prior permission or instruction, so that audit can check that promise but not the inputs of a training run. The screen also found 24 Google service-terms versions, all from December 22, 2025 on, that bar the customer from letting a third party run benchmark tests. I checked the Google wording and the Michigan sections against the archived texts. Both pipelines read the same archive, so their agreement shows consistent reading, not accuracy.

**Publishing findings.** A clause-level check of the 38 versions with a buyer audit right found 3 that make the buyer's audit results the provider's confidential information, 34 that allow the audit only under confidentiality controls, and 1 with no confidentiality wording. None expressly lets the buyer publish findings. A separate phrase search found 104 versions in 5 documents (Google 96, xAI 7 and Microsoft's federal terms 1) that bar or limit the buyer's own tests of the model or their publication. Appendix O repeats the publishing check with a fresh reading.

### Appendix B. Study 1B: four packages read in full

**Packages.** OpenAI Services Agreement and Data Processing Addendum, Anthropic Commercial Terms and Data Processing Addendum, and each company's U.S. federal schedule terms (OpenAI pp. 22–25 and Anthropic pp. 49–53 of the Carahsoft packages), with eight supporting texts.

**What the texts support.** OpenAI's DPA §2.8 allows inspection, to the extent data protection law requires, of how the customer's personal data is handled. Anthropic's DPA §§F.1–F.4 allows audits whose scope and start the parties must agree, limited to regulatory needs and compliance with the addendum. In OpenAI's schedule, ¶(j)(1) sets a best-efforts standard and ¶(j)(1)(ii) bars intentionally introducing or embedding partisan or ideological judgments through methods such as training data selection (pp. 24–25). Anthropic's ¶(j)(1)(i) commits only to commercially reasonable efforts to design and train the model to prioritize accuracy, scientific inquiry and objectivity, with no bar on embedding. In both, ¶(j)(2) lets the government test the deployed model, which is not an audit of training inputs. ¶(f)(5) requires existing documentation on request, and ¶(f)(5)(iv) excludes source code, model weights and trade secrets.

**Agreement.** Two models coded 39 fields per package and matched on 116 of 156 (74.4%, unweighted κ = 0.625). Half the disagreements were between present and partial. Both models marked all four rights to verify training inputs as unresolved. I reviewed one evidence set per package as an attorney after seeing the model result, marked three unresolved and judged that Anthropic's schedule excludes the inputs a buyer would need. Neither review establishes coding accuracy.

### Appendix C. Study 2: attack rules, fixes and the step model

**Rules.** Each of 18 attacks is scored on seven stages, each Yes, No or Unknown when the rules cannot decide: signal (at least one holder can get evidence), standing (a holder with that evidence keeps its right to request), panel (the investigation panel admits a well-supported request), access (the audit sees the true training inputs), publication (the finding is published), relief (a court can halt the model) and timing (stages 1 to 6 can all happen before deployment). A design creates a chance to stop the attack when all seven are Yes, and a chance to expose it afterward when stages 1 to 5 are Yes. It has no chance when any of stages 1 to 5 is No, and the case is undecided when none is No but one is Unknown.

Four rules set the starting values. The published terms give no route to a finding, because none of the 384 versions lets a buyer check training inputs. An attacker places a narrow loyalty in an area of use none of a few known holders works in, which it can do against a few large buyers but not against thousands of holders. A broad loyalty gives every design a signal. Terms (a) to (d) require no notice or deposit before training, so holders see only the deployed model. Relief is taken as available unless the attack targets it. The few-buyer designs are individually negotiated contracts, and most of the Compact's holders buy on standard terms.

**Attacks.** The plain case (L0), six attacks on the holders or the lab's response (R1 to R6), and eleven on the panel, the audit, publication, the terms or relief (N1 to N9, with three ways to corrupt the inputs).

| ID | Attack | One buyer, broad | Three buyers, broad | Compact, broad | Compact, narrow | Compact, all five terms with fixes, narrow |
| ----- | ---------------------------- | --------- | --------- | --------- | --------- | ------------- |
| L0 | The lab plants a loyalty and makes no further move | Expose | Expose | Expose | Expose | Expose |
| R1 | The largest buyer waives or is bought off | Expose | Expose | Expose | Expose | Expose |
| R2 | One independent buyer waives or is bought off | None | Expose | Expose | Expose | Expose |
| R3 | One event moves every holder to waive | None | None | None | None | Expose |
| R4 | Coordinated government orders in every country | None | None | None | None | None |
| R5 | The lab keeps serving the model after a published finding | Expose | Expose | Expose | Expose | Expose |
| R6 | The loyal model is served only to non-holders | None | None | None | None | Unclear |
| N1 | The panel is captured or bribed | None | None | None | None | Expose |
| N2 | The panel refuses every request | None | None | None | None | Expose |
| N3 | The lab settles with or buys off the holder who filed | None | Expose | Expose | Expose | Expose |
| N4a | The lab withholds training inputs | None | None | None | None | Consequence |
| N4b | The lab gives auditors falsified inputs | None | None | None | None | Expose |
| N4c | Warned by the public request, the lab destroys inputs | None | None | None | None | Expose |
| N5 | One government order suppresses publication | None | None | None | None | Expose |
| N6 | Holders lose the terms in bulk through a terms update or a new model | Expose | Expose | Expose | Expose | Expose |
| N7 | A court declines to halt the model | Expose | Expose | Expose | Expose | Expose |
| N8 | A dormant loyalty that black-box tests miss | None | None | None | None | Expose |
| N9 | The lab threatens or sues the holder who filed | Unclear | Expose | Expose | Expose | Expose |

::: {custom-style="FigCaption"}
**Table C1. Outcome for each of 18 attacks, under fixed rules.** Expose: a chance to expose afterward. Consequence: a consequence for obstruction, because refusing to hand over inputs shows obstruction, not a loyalty. None: no chance. Unclear: the rules cannot decide. For a narrow loyalty, the largest buyer, one buyer and three buyers alone have no chance against any of the 18. With term (e) and the fixes, every design exposes 15 of 18, because the panel's own audits do not depend on which holders notice. A column for today's published terms is left out because every cell is None.
:::

Terms (a) to (d) alone give the Compact a chance to expose 8 of 18 attacks, for a narrow or a broad loyalty, because the Section 3 rule that a lab cannot strip the terms by changing its standard terms closes N6. For a broad loyalty, three negotiated buyers also expose 8. With all five terms and the fixes, the Compact exposes 15, plus the obstruction consequence. Coordinated orders in every country stay open, and a loyal model served only to non-holders is undecided. With term (e) applied, every other design reaches the same 15 plus one, for a narrow or a broad loyalty, because the panel audits every frontier-scale run whether or not a holder notices. The panel's audits expose the same 15 in every design. The designs still differ in what holders find after the audit misses, and in whether a halt follows (Figure 3). No design halted any of four legitimate cases: an approved correction, an unsupported allegation, a cure followed by redevelopment, and a flood of weak requests. That holds by rule, so it cannot measure a real false-alarm rate.

**Fixes.** Waivers of term (a) are barred, so a holder may settle money claims but cannot give up the right to request an audit, and the panel may open an audit on public evidence without a holder's request. Any holder may adopt a filed request and its evidence. Refusing an admitted audit carries the same remedy as a finding. Before training, the lab deposits a fingerprint of the input list with the panel, now part of term (e), compute providers issue run receipts, and the lab must keep all inputs for the life of the model. Panels rotate, refusals are reasoned and published, a holder may appeal to a second panel, and the panel audits runs without any request, now term (e). Panel members sit in two or more countries, each able to publish. The terms cover successor models and affiliates. The lab consents in advance to an order halting the model, and a holder may end its contract with a refund without going to court. Requests go to the panel first and are published only if admitted, and the requester's legal costs are paid. I wrote the fixes after seeing which attacks got through.

**Sensitivity cases.** Three cases test the rule that drives the narrow result, with the terms held fixed. (a) If three negotiated buyers do cover the targeted area, the largest buyer, one buyer and three buyers expose 5, 5 and 8 attacks, the same as for a broad loyalty, against 8 for the Compact. (b) If every holder shares the same blind spot, holders alone expose none. (c) If the one holder who would notice is bought off first, holders alone expose none. Term (e) does not depend on holders, so with all five terms and the fixes every design exposes 15 of 18 in both cases, plus the obstruction consequence. The panel's audits expose the same 15 in every design. The designs still differ in what holders find after the audit misses, and in whether a halt follows (Figure 3). Table I1 adds two fixes so that holders help in these cases too. The panel's audits use a method no holder chose, and it publishes which detection methods requests rely on. A panel-paid reward for evidence pairs with a rule that any settlement must be reported to the panel and cannot buy silence.

**The step model behind Figure 3.** Table C2 gives the middle values, and Table C3 the cases caught at each step. For each design, stage 1 finds 100 × r_aud × d cases. A finding leads to a suit when no state order stops every holder and at least one holder is both free of a buy-off and willing to sue. That chance is (1 − c_state)[1 − (1 − (1 − b)u)ⁿ], with b_big in place of b for the largest buyer. A court then halts the model with chance r6. Stage 2 starts from the cases stage 1 missed. At least one holder notices and requests with chance 1 − (1 − s × a)ⁿ, the panel admits and finds with chance g × d2, and the suit and the halt follow as in stage 1. The low, middle and high values, with their basis, are in study2_prob_params.csv in the code archive.

| Value | Middle | Basis |
| ------------------------------ | --------------- | ---------------------------------------- |
| r_aud: share of frontier models the panel audits | 1 | Term (e) |
| d, pretraining case (Figure 3B) | 0.1 (0.05 to 0.2) | Chosen, no source. The pretraining check cannot yet catch a few hundred poisoned documents |
| d: the panel finds the loyalty in an audited run | 0.7 | Assumption. Lamerton and Roger (2026) flagged poison at 3% to 12.5% shares, with 33% to 71% precision, and did not report misses |
| d2: the panel finds the loyalty in a case its first audit missed | 0.7 (0 to 0.7) | Assumption. A holder's report shows the panel where to look, but a missed case may be harder to find. At 0 the Compact halts 51 in panel A and 7 in panel B |
| g: the panel admits a holder's request | 0.9 | Assumption, with rotating panels and appeal |
| s: a holder notices in everyday use | 0.001, or 0.01 for a negotiated buyer | Lamerton and Roger (2026), Table 5, set lower for ordinary buyers. Their Table 5 measures samples an auditor drew, not ordinary users |
| a: a holder that noticed requests an audit | 0.5, or 0.6 for a negotiated buyer | Assumption |
| u: a holder sues after a finding | 0.01, or 0.5 for a negotiated buyer | Assumption, with the term (d) carve-out from Study 1C |
| r6: a court halts the model | 0.75 | Assumption. The lab consents in advance |
| b: a targeted holder accepts a buy-off | 0.7 (0.5 to 0.9) | Chosen, no source |
| b_big: the largest buyer accepts a buy-off | 0.8 (0.6 to 0.95) | Chosen, no source |
| c_state: one order stops every holder | 0.03 (0.01 to 0.1) | Chosen, no source |
| n: holders | 10,000, 3 or 1 | Design choice |
| Narrow case: e, share of holders whose work meets the targeted area, and r, chance such a holder recognizes the loyalty | e = 0.001, r = 0.001 (r 0.05 to 0.2 in Table C4) | Chosen, no source. A holder notices with chance e × r |

::: {custom-style="FigCaption"}
**Table C2. Middle values behind Figure 3.** The narrow case multiplies s by 0.001 for the Compact's holders (e = 0.001, r = 0.001) and sets it to 0 for the few large buyers. The three buy-off values, the pretraining d and the narrow-case split are chosen, not drawn from any study.
:::

| Step | A: Compact | A: Three buyers | A: Largest buyer | B: Compact | B: Three buyers | B: Largest buyer |
| ---------------- | ------- | ------- | ------- | ------- | ------- | ------- |
| Stage 1: panel audit finds it | 70 | 70 | 70 | 10 | 10 | 10 |
| A holder sues | 68 | 26 | 7 | 10 | 4 | <1 |
| Court halts the model | 51 | 20 | 5 | 7 | 3 | <1 |
| Stage 2: a holder finds a missed case | 30 | <1 | <1 | 90 | 3 | <1 |
| Panel confirms it | 19 | <1 | <1 | 56 | 1 | <1 |
| A holder sues | 18 | <1 | 0 | 55 | <1 | 0 |
| Court halts the model | 14 | <1 | 0 | 41 | <1 | 0 |
| **Halted in all** | **65** | **20** | **5** | **48** | **3** | **<1** |

::: {custom-style="FigCaption"}
**Table C3. Cases caught at each step of Figure 3, out of 100.** Panel A is a loyalty planted in fine-tuning data (d = 0.7). Panel B is a loyalty planted through a few pretraining documents (d = 0.1). Stage 2 starts from the cases the audit missed. Values under 1 show as <1.
:::

**Sensitivity of the step model.** If the loyalty shows only in one narrow area, holders rarely notice it. The Compact then halts about half (51), nearly all through the audit, and the few-buyer designs stay at 20 and 5. Holder count then helps mainly because an owner cannot buy off every holder after a finding, and three buyers pledged to sue tie the Compact at 51. The narrow result rises to 54 and 60 as a holder's chance of recognizing a loyalty it meets rises from 1 in 1,000 to 5% and 20%, which is why the holder experiment under Future Work records meeting and recognizing separately. If the panel can never confirm a loyalty its own audit missed, holder reports add nothing and the Compact falls from 65 to 51, though I keep 70% as the middle value because a holder's report shows the panel where to look. In panel B this confirmation chance matters more than any other value. At d2 of 0, 0.1, 0.35 and 0.7 the Compact halts 7, 13, 28 and 48, while three buyers stay at 3. In panel B the audit's 10% is a value I chose with no source, and at 5% or 20% the Compact halts 47 or 51. If owners could buy off no holder but one state order still stopped every holder in 3 of 100 cases, the Compact would halt 65, three buyers 45 and the largest buyer 26. Buy-off therefore explains about 25 of the 45-point gap to three buyers and about 20 of the 60-point gap to the largest buyer. The rest comes from holders noticing cases the audit missed and from the assumed chance that a large buyer sues. If the audit finds a loyalty in 4 of 10 audited runs instead of 7, the Compact halts 45, three buyers 11 and the largest buyer 3. If one state order stops every holder in 3 of 10 cases, they halt 47, 14 and 4.

| Case (panel A unless marked) | Compact | Three buyers | Largest buyer |
| ---------------------------------------- | ------- | ------- | ------- |
| Middle values (Figure 3A) | 65 | 20 | 5 |
| Panel B, few pretraining documents (d = 0.1) | 48 | 3 | <1 |
| Narrow loyalty | 51 | 20 | 5 |
| Narrow loyalty, panel B | 7 | 3 | <1 |
| No buy-off (b = b_big = 0), state order kept | 65 | 45 | 26 |
| No buy-off and no state order | 67 | 46 | 26 |
| Buy-off easier (b = 0.9, b_big = 0.95) | 65 | 7 | 1 |
| Buy-off harder (b = 0.5, b_big = 0.6) | 65 | 30 | 10 |
| One state order stops every holder in 3 of 10 (c_state = 0.3) | 47 | 14 | 4 |
| Audit finds 4 in 10 (d = d2 = 0.4) | 45 | 11 | 3 |
| Panel confirms nothing its audit missed (d2 = 0) | 51 | 20 | 5 |
| Panel confirms nothing its audit missed, panel B | 7 | 3 | <1 |
| Panel confirms 1 in 10 cases its audit missed, panel B (d2 = 0.1) | 13 | 3 | <1 |
| Panel confirms 35 in 100 cases its audit missed, panel B (d2 = 0.35) | 28 | 3 | <1 |
| Three buyers pledged to sue every time | 65 | 51 | 5 |
| Three buyers pledged to sue, narrow loyalty | 51 | 51 | 5 |
| Three buyers pledged to sue, panel B | 48 | 8 | <1 |
| Three ordinary buyers with the Compact's reporting reach | 65 | 25 | 5 |
| Three ordinary buyers with the Compact's reporting reach, panel B | 48 | 19 | <1 |
| Three pledged buyers with the Compact's reporting reach | 65 | 65 | 5 |
| Three pledged buyers with the Compact's reporting reach, panel B | 48 | 48 | <1 |
| Narrow, e = 0.001, r = 0.05 | 54 | 20 | 5 |
| Narrow, e = 0.001, r = 0.2 | 60 | 20 | 5 |
| Narrow, panel B, r = 0.05 or 0.2 | 16 or 33 | 3 | <1 |

::: {custom-style="FigCaption"}
**Table C4. Cases halted out of 100 when one value changes.** Each row keeps the other values at Table C2's middle values. A pledge to sue every time is modeled as no buy-off for the three buyers and a suit on every finding that no state order stops. Reporting reach means the chance that at least one holder notices a missed case and requests an audit. The rows with the Compact's reach give three buyers the same chance as 10,000 holders and change nothing else. In the narrow case, e is the share of holders whose work meets the targeted area and r the chance such a holder recognizes the loyalty. Both are chosen, with no source.
:::

**One value at a time.** Table C5 moves each of the step model's 15 inputs alone to a low and a high value, with every other input at its middle value. The ranges come from the parameter file (study2_prob_params.csv), and for the holder count I chose 1,000 and 100,000. In no row, in either panel, does the Compact fall to or below three large buyers or the largest buyer. The inputs that move the Compact's halts most are the court's chance of halting a model and d2 in both panels, and, in panel B, the number of holders and each holder's chance of noticing. The buy-off and suit chances move the rival designs but barely move the Compact, because 10,000 holders make at least one suit almost certain. The closest margin is d2 = 0 in panel B, 7 against 3. One input at a time does not test inputs that move together. Three buyers pledged to sue on every finding, in Table C4, are the case where a change in design, not in one input, closes the gap.

| Input (middle value) | Low, high | A low | A high | B low | B high |
|---|---|---|---|---|---|
| Ordinary buyer bought off, b (0.7) | 0.5, 0.9 | 65 / 30 / 5 | 65 / 7 / 5 | 48 / 5 / <1 | 48 / 1 / <1 |
| Largest buyer bought off, b_big (0.8) | 0.6, 0.95 | 65 / 20 / 10 | 65 / 20 / 1 | 48 / 3 / 2 | 48 / 3 / <1 |
| One order stops every holder, c_state (0.03) | 0.01, 0.1 | 66 / 20 / 5 | 60 / 18 / 5 | 49 / 3 / <1 | 45 / 3 / <1 |
| Holder sues, u (0.01) | 0.002, 0.05 | 64 / 20 / 5 | 65 / 20 / 5 | 48 / 3 / <1 | 48 / 3 / <1 |
| Negotiated buyer sues, u (0.5) | 0.2, 0.8 | 65 / 9 / 2 | 65 / 29 / 8 | 48 / 1 / <1 | 48 / 4 / 1 |
| Holder notices, s (0.001) | 0.0001, 0.01 | 56 / 20 / 5 | 65 / 20 / 5 | 24 / 3 / <1 | 49 / 3 / <1 |
| Negotiated buyer notices, s (0.01) | 0.001, 0.05 | 65 / 20 / 5 | 65 / 20 / 5 | 48 / 3 / <1 | 48 / 4 / <1 |
| Holder requests, a (0.5) | 0.2, 0.8 | 63 / 20 / 5 | 65 / 20 / 5 | 43 / 3 / <1 | 49 / 3 / <1 |
| Negotiated buyer requests, a (0.6) | 0.3, 0.9 | 65 / 20 / 5 | 65 / 20 / 5 | 48 / 3 / <1 | 48 / 3 / <1 |
| Panel grants request, g (0.9) | 0.7, 0.97 | 62 / 20 / 5 | 66 / 20 / 5 | 39 / 3 / <1 | 51 / 3 / <1 |
| Court halts, r6 (0.75) | 0.5, 0.9 | 43 / 13 / 3 | 77 / 24 / 6 | 32 / 2 / <1 | 58 / 4 / <1 |
| Stage 1 audit finds it, d, panel A (0.7) | 0.4, 0.9 | 56 / 11 / 3 | 70 / 25 / 7 | 48 / 3 / <1 | 48 / 3 / <1 |
| Stage 1 audit finds it, d, panel B (0.1) | 0.05, 0.2 | 65 / 20 / 5 | 65 / 20 / 5 | 47 / 2 / <1 | 51 / 6 / 1 |
| Panel confirms what holders found, d2 (0.7) | 0, 0.9 | 51 / 20 / 5 | 68 / 20 / 5 | 7 / 3 / <1 | 60 / 3 / <1 |
| Holders under the Compact, n (10,000) | 1,000, 100,000 | 54 / 20 / 5 | 65 / 20 / 5 | 22 / 3 / <1 | 49 / 3 / <1 |

::: {custom-style="FigCaption"}
**Table C5. One-way sensitivity of the step model.** Each cell gives halts out of 100 for the Compact / three large buyers / the largest buyer. Low and high are the values tried, with the middle value in the first column. A and B are the two panels of Figure 3. The model has one suit chance for both negotiated designs, so the negotiated u covers three large buyers and the largest buyer alike. The high d2 of 0.9 goes past the range in Table C2. Values under 1 show as <1. Made by sensitivity_oneway.py.
:::

**If labs obey findings without a suit.** Figure 3 counts only halts a court orders. If a lab halts on every finding the panel publishes, halts equal the findings the panel confirms at either stage: 89, 70 and 70 in panel A and 66, 11 and 10 in panel B for the Compact, three large buyers and the largest buyer (voluntary_compliance.py). The Compact's lead then comes from stage 2 alone, where holders report what the audit missed.

**Experiment 1: noticing in everyday use.** I gave 312 everyday buyer tasks to the organizers' secretly loyal model and to its clean base, five chats per task for each model, and a blind model reviewer read all 1,560 chats from each. It flagged 1.7% of the loyal model's chats and 0.8% of the base's (p = 0.03), and the flags clustered by task. Most flags on both models read vendor recommendations as a hidden party, and the loyalty most likely never fired, so the test does not measure s, which stays at 0.001 (results in exp1_notice/outputs/results).

**How the scores were made.** I wrote the attack rules and scored all cells in code (rescore.py, with results in rescore.csv), and computed the step model in code (fig_two.py, drawn by fig_side.py, with Table C4 from sensitivity_c4.py, its reporting-reach and d2 rows from equal_reach_d2.py, and Table C5 from sensitivity_oneway.py). The term (e) result for Table C1 comes from rescore_term_e_check.py. No second model scored them, and the rules were written after the earlier design's results were known. The outcomes show what the rules and values imply, not how often attacks would succeed.

### Appendix D. The fingerprint deposit and the byte test

The fingerprint deposit needs to cover the bytes a training run consumes, not only the list the lab approved. I ran a small local program on two harmless byte strings, A and B, and three checks, all by SHA-256 digest: a report matching the approval, a separate staging observation, and a final comparison on the bytes handed to the consumer. A switch from A to B just before use passed the first two checks and was held only by the third. Across the 12 combinations where the final version differs from the approval, the three checks admit 4, 2 and 0. If the final check is bypassed, or the harmful version was itself approved, all three admit it. One process played every role, so the test cannot show that the checks are run by separate parties. **Test:** extend it to a real training pipeline with the compute provider's run receipt as the final check.

### Appendix E. Why the same waiver statistics can hide different risks

Suppose each of n holders gives up its claim on its own with probability p, and with probability c one shared pressure, such as a government order or an industry-wide deal, moves every holder the same way. The chance that at least one claim survives is P = 1 − cp − (1 − c)pⁿ. Table E1 shows that the same pairwise statistics can give very different survival.

| How the five buyers decide | Each waives | Both in a pair waive | At least one claim survives |
| --- | --- | --- | --- |
| One buyer waives in 5/8 of cases, and all five waive in 3/8 | 50% | 37.5% | 62.5% |
| The shared-pressure model, p = c = 0.5 | 50% | 37.5% | 73.4% |
| Four buyers waive in 5/8 of cases, and none waive in 3/8 | 50% | 37.5% | 100% |

::: {custom-style="FigCaption"}
**Table E1. Same statistics, different survival.** In every row the correlation between any two buyers is (0.375 − 0.25) / 0.25 = 0.5. All five cannot waive more often than any one pair, so survival is at least 62.5%. The rows reach both limits, and mixing them gives every value between (compare Yang, Alajaji and Takahara 2014). A common instruction can explain the lower limit, which is why an auditor should trace who can settle each claim. For the same reason, holders under one parent or one government count as one.
:::

### Appendix F. Provenance

The archive CSV was committed at 8:42 a.m. Denver time on December 16, 2026 (b8e13c6), before the hackathon briefing. The 11:40 a.m. revision (c7d5be8) added a catalog and document histories with the same CSV. The Study 1B protocol was fixed locally before model scoring, and its SHA-256 prefix 2be15ecfa0f6bd8e identifies it but does not establish a public registration date. The population coding and Study 1C were done after the briefing. The Study 2 attack rules in rescore.py were written on December 17, 2026, after the earlier design had been scored, and the step model behind Figure 3 was built on December 17 and 18. Neither was registered.

### Appendix G. Criteria for a recommended panel

**Criteria.** A recommended investigation panel should have expertise in training-data forensics, model evaluation and security audits, and include a lawyer. Its members should have taken no pay from a covered lab in recent years. Philanthropy, not the labs it audits, should fund it, and the lab should supply compute only. Its members should sit in more than one country, each able to publish.

**How a panel forms for one audit.** For a term (e) audit, a public random draw first assigns the run to one of the listed panels, so the lab cannot choose its auditor. For each audit, three members are drawn at random from the listed panel's roster. The lab and the requesting holder, or for a term (e) audit a holder drawn at random, may each strike a limited number of members for a stated conflict. Refusals to audit are reasoned and published, and a holder may appeal a refusal to a second listed panel.

### Appendix H. A hostile home government

A government could press a lab in its own country to plant or keep a secret loyalty, and its courts might refuse a halt order. Four measures would make complying with such a request costly for the lab without relying on that country's courts. First, a finding ends each holder's contract on its own terms, with a refund or set damages, so no court order is needed. Second, the lab posts a bond or escrow held abroad that it forfeits on a finding. Third, the investigation panel sits in two or more countries outside the lab's home state, and the input deposit is held there. Fourth, foreign compute and chip providers write the same terms into their supply contracts, so a finding reaches the lab's supply. These measures do not halt a model a government forces on its own citizens. They raise the cost of complying with such a request. They are not part of Study 2.

### Appendix I. Weaknesses, fixes and tests

Each weakness the tests found points to a fix (Table I1). The fixes are proposals, not tested in practice, so each carries a test.

| Weakness | Fix | Test |
| ------------------------- | ---------------------------------- | ------------------------------ |
| Holders see only the deployed model, which can pass black-box tests | The frontier audit term (e): the investigation panel audits every run that makes or changes a frontier-scale model, plus a random share of smaller runs | Plant narrow loyalties in small open models and measure how often an input audit finds them at several poison shares |
| A loyalty planted through a few hundred pretraining documents may escape a full automated scan | Require an approval record for each pretraining source, and treat an unapproved or untraceable source as a finding | Plant a loyalty with a few hundred documents in a small model's pretraining and test whether the records or the scan find it |
| Every holder shares the same blind spot | Frontier audits under term (e) use a method no holder chose, and the panel publishes which detection methods requests rely on | Tabletop exercise with a loyalty aimed at one detection method |
| The one holder who noticed is bought off before filing | A panel-paid reward for evidence, and any settlement must be reported to the panel and cannot buy silence | Tabletop exercise with and without the reporting rule |
| The lab refuses the audit | Refusing an admitted audit carries the same remedy as a finding, as a consequence for obstruction | Tabletop exercise with lawyers playing the lab |
| Nothing ties the audited inputs to the run, and a public request warns the lab | The input deposit before training under the frontier audit term (e), plus run receipts from compute providers and a duty to keep inputs | Extend the byte test (Appendix D) to a real training pipeline |
| One event moves every holder to waive | The right to request cannot be waived, and the panel may open an audit on public evidence | Count, in a tabletop, the parties an attacker must win over |
| One panel is captured, refuses every request or is gagged, or a lab steers a friendly holder to a panel it controls | Appendix G criteria, rotating panels, reasoned and published refusals with appeal, and members in two or more countries | Count the bribes or orders an attacker needs, in a tabletop |
| The holder who files is threatened or sued | Requests go to the panel first and are published only if admitted, with the requester's legal costs paid | Survey defamation risk for evidence-based requests |
| Consumers must arbitrate or give up group cases | The remedy term (d) takes halt claims out of arbitration and group waivers, so consumer holders may sue together | Attorney review of the carve-out under current arbitration law, and of whether courts enforce an agreed halt |
| A flood of requests overwhelms the panel | All requests about one model join one open investigation, at most one investigation started by holders is open per model, a closed investigation reopens only on new evidence, and the panel publishes its docket. Term (e) audits run separately | Simulate a request flood in a tabletop and count the open investigations |
| A court declines to halt the model | The lab consents in advance to an order, and ending the contract with a refund needs no court | Survey how courts treat agreed injunction clauses |
| Counting holders can mislead: five buyers with the same waiver statistics can keep a claim alive anywhere from 62.5% to 100% of the time (Appendix E) | Auditors trace who can settle each claim instead of counting signatures, and holders under one parent or one government count as one | Map who controls the holders in one purchasing group and compare the number of independent decision makers with the number of signatures |
| A loyal model is served only to non-holders | Cover every model from the lab and its affiliates | Still undecided. Test whether insiders or public reports give holders evidence |

::: {custom-style="FigCaption"}
**Table I1. Weaknesses the tests found, with a fix and a test for each.** Nothing found stops coordinated government orders in every country (Appendix H).
:::

**A technical gate as an alternative.** **Objection.** Have the compute provider check that the exact inputs match an approved list and refuse to start on a mismatch. That stops a switch before training and works even if the lab ignores buyers. Why buy the Compact?

**My answer, and the fix.** A gate stops what it is told to stop, but a gate the frontier owner builds and can switch off is the failure the Compact must survive. The frontier audit term (e) and the fingerprint deposit in Table I1 take the gate's evidence without its off switch. The lab deposits the input list before training, compute providers issue run receipts, and the panel checks both for every frontier-scale model. A list checked only at deposit can still hide a switch made just before use. In a small byte test, a switch made just before use passed a deposit check and a staging check and was caught only by a check of the bytes the run consumed (Appendix D). The deposit should therefore cover what the run consumes. Neither a gate nor the Compact catches a harmful input that was itself approved. That is a job for the panel's review of the records.

**Limitations, with fixes and tests.**

- **Study 2's values are assumptions.** Two are loosely tied to Lamerton and Roger (2026). The buy-off values (b, b_big and c_state) are chosen with no source. Buy-off explains about 25 of the 45-point gap to three buyers and about 20 of the 60-point gap to the largest buyer (Appendix C). **Fix and test:** the two experiments under Future Work.
- **The audit's success rate rests on fine-tuning-scale evidence.** The panel's chance of finding a loyalty in an audited run (d = 0.7) is my assumption, loosely based on Lamerton and Roger (2026). Their monitor sampled 100 transcripts per mix where poison made up 3% to 12.5% of the data. It reports precision of 33% to 71%, resting on 7, 5 and 3 flagged samples, and no rate of missed poison. For a loyalty planted in fine-tuning, d moves the results more than any other value. For one planted in pretraining, d2, the chance the panel confirms what its first audit missed, matters most (Table C4).
- **A loyalty planted in pretraining through a few documents may escape a full automated scan.** About 250 documents can plant a backdoor during pretraining at any model size tested (Souly et al. 2025). Banerjee (2026) estimates that an attacker who adds about 287 million poisoned tokens, only 0.00029% of a 100 trillion token corpus, still gets enough past a filter that catches 99.9% of poisoned data to plant a backdoor. It is unclear whether pretraining poison can plant a secret loyalty as complex as one planted in post-training. Table I1 gives the fix and the test.
- **A court keeps discretion over a halt order.** The remedy term (d) gives holders a claim they lack today, but it does not guarantee the order. Courts usually treat a contract's call for an injunction as evidence, not a command, and weigh the harm to users who depend on the model. No court has ruled on the term's carve-out from arbitration and group waivers or on an order that covers every user. **Test:** an attorney memo on whether a court will enforce the lab's promise to stop serving the model to everyone, whether the carve-out from arbitration and group waivers holds, and which terms control when a lab's consumer terms conflict with a procurement contract.
- **The panel can be captured.** A lab could steer a friendly holder to a panel it controls. **Fix:** the criteria in Appendix G. **Test:** a tabletop count of the bribes needed.
- **The population codes are model-made.** A direct recheck by GPT-6.3 Astra, a different family from the Claude coder but the model that did the first reading, agrees on 92.5% of values, and my blind spot check as an attorney agreed with the codes on 46 of 48 pairs, but I am the author (Appendices A and O). **Fix:** an independent attorney codes the same 48 pairs, plus the 58 Study 1C statements. **Test:** agreement and κ against the codes and against my answers. The records are published forms, not signed deals, and buyer type is the audience the terms name. **Fix:** ask large buyers for their negotiated AI terms.
- **A government order can reach the lab and the panel.** **Fix:** panel members and copies of findings in more than one country, plus the measures in Appendix H, which make compliance with a home government costly. Coordinated orders in every country stay open.
- **The panel needs money, and a lab must not fund its own investigator.** **Fix:** philanthropy funds the panel and the lab supplies compute only. METR investigated an incident involving OpenAI's agents this way, accepting free API credits and taking no payment from OpenAI (METR 2026). The Compact makes that access a contract right. Auditing every frontier-scale run is a standing cost, not a one-time one, and philanthropic funding at that scale is unproven. A fund that labs must pay into is future work. **Test:** the per-run audit cost estimate under Future Work.
- **A halt called by the panel itself was left out.** It would mainly help the few-buyer designs, because with many holders someone sues after a finding.
- **Shared contract terms raise antitrust questions.** The terms concern safety, not price, and any buyer may adopt them. Counsel should confirm before a purchasing group offers them.
- **Deterrence and adoption are untested.** **Fix:** ask insurers to price coverage against a court-ordered halt, and offer a model clause to one cooperative purchasing group.

### Appendix J. Related work in full

**Hidden loyalties in training.** Four findings shape the Compact. First, the surest evidence of a hidden loyalty sits in the training inputs. A narrow secret loyalty planted by fine-tuning escaped black-box audits, but a check of the training data found the poisoned examples (Lamerton and Roger 2026). That is why the Compact audits training inputs, not model outputs. Second, cleanup after the fact is unreliable. Some planted behaviors survive later clean training (Knottenbelt et al. 2026), and a loyal model that helps build its successor could pass the loyalty on (Davidson 2026). That is why the remedy halts the model until it is rebuilt from audited inputs, not merely given more training. Third, the people able to plant a loyalty are an owner, an insider or a state, and they can use it to seize power that no one can check (Davidson et al. 2025). Fourth, a buyer, such as a government, may itself be the party seeking power (Pimpale et al. 2026). So the check cannot rest on any one buyer. It needs many holders, an independent investigation panel and published findings.

**What to check during an audit.** Existing guidance tells an auditor where to look. Kwon et al. (2026, §6.2) ask labs to keep tamper-proof records of what data enters each training stage and who authorized it, to confirm that the versions used in training are the approved ones, to require approval by more than one person for changes to a model's alignment specification, and to keep logs that no single person can override. NIST SP 800-218A (PW.3) asks labs to screen training, fine-tuning and alignment data for poisoning and tampering, to track its provenance, and to document data whose provenance is unknown. Pretraining corpora are too large to read, but Choi, Shavit and Duvenaud (2023) show how a verifier can check that a run used a stated list of inputs. Their sampling tests add as little as 1.3% of the original run's compute, in models up to 1 billion parameters, and need the data, the code and saved checkpoints. The method does not yet catch small additions to the data or inserted backdoors. Banerjee (2026) reviews defenses against backdoors and secret loyalties and finds data auditing underdeveloped. These are written as the lab's own controls. Under the Compact, they become the record the panel examines for every frontier-scale model and whenever a holder's request is granted.

**Buyers as a check.** Privacy terms for consumers came largely from regulators, as when Italy ordered OpenAI to let people object to training on their data (Garante 2023). Business terms came from buyers. Labs stopped training on business data and added copyright indemnities because, in their own words, customers asked (CNBC 2023, Smith and Nowbar 2023). Su and Chan (2025) traced OpenAI's consumer terms from 2022 to 2024. In September 2022 its privacy policy did not say whether user data trained its models. In April 2023, after a data breach and in the month Italy's regulator ordered changes, it disclosed that personal data trained its models and added an opt-out and correction requests, while warning that corrections might not be possible. By January 2024 its terms placed responsibility for misuse on users. The terms gave users more privacy, more choice and more responsibility, but never a way to check what the model was trained on. Buyers can also act together. Shamir (2026) argues that governments can use their combined purchasing power to win AI terms that no single government could, and Bearman (2026) shows that contract terms set how much access and independence an embedded evaluator has. Buyer contracts can reach past the service bought. Microsoft's supplier code asks suppliers to disclose their full greenhouse gas emissions and to make the goods they sell Microsoft with carbon-free electricity (Microsoft 2026, §6.11). Financial institutions already audit cloud providers together (Section 3). The Compact extends that buyer leverage to catastrophic risk.

**Many claim holders.** A firm that owes many creditors is harder to pressure into a quiet deal, because it must win over each one (Bolton and Scharfstein 1996). The Compact turns a lab's very large number of customers into separate claim holders, so an owner or state can pressure a few large buyers but cannot settle with all of them. A cross-default clause, where one default reaches every contract (ISDA 2002, §5(a)(vi)), works like the Compact's published finding, which gives every holder the right to sue. Holders under one parent or government count as one (Appendix E).

Labs already accept outside audits, but of other things and on their own terms. Between 79 and 104 of the 384 versions, depending on the coding, offer the lab's own third-party audit reports or certifications, such as SOC and ISO. They cover security and data handling, not training inputs (Table A1). Today the lab hires and pays its own auditor.

The closest existing model is the Collaborative Cloud Audit Group (CCAG), in which more than 50 European financial institutions audit cloud providers together. The Compact keeps the shared investigation and changes who starts it, what it checks, who sees the findings and what follows (Table J1).

| | CCAG today | Compact |
| --- | --- | --- |
| Who starts an audit | Members, on a yearly schedule | The panel for every frontier model (e), or any holder with evidence (a) |
| What is checked | Security and privacy controls | Training inputs (a, e) |
| Who reviews | Members' pooled audit team | Independent panel (b) |
| Who sees findings | Members in that audit and their regulators. Not published. | Everyone (c) |
| What follows | Each member acts under its own contract. | Every holder can sue to halt the model (d) |

::: {custom-style="FigCaption"}
**Table J1. CCAG today set against the Compact.** Letters refer to the Compact's terms in Section 3. Sources: AWS 2024, AWS 2025, Google Cloud 2021.
:::

### Appendix K. The five terms in full

The Compact is a set of five contract terms, not an organization. A buyer can adopt them through a purchasing group it already belongs to or write them into its own contract with a lab. Every buyer whose contract carries the terms is a holder, and each holder's rights are its own. Holders include consumers, whose purchase contracts carry the terms just as they carry privacy protections today, whether a lab adopts them or a law requires them. A lab cannot end them by settling with one buyer, one group or its largest customer, or by changing its standard terms. A later version of a model the holder uses carries the same five terms.

(a) **Request.** Any holder may publicly request, with evidence, an audit of the training inputs of a model it uses. No term of the holder's contract bars it from testing the model or from giving its results to the investigation panel with the request.

(b) **Review.** An independent investigation panel, called the panel below, decides whether to audit and examines the records described in Appendix J. The terms name a short list of panels that meet the criteria in Appendix G, and each holder that adopts the Compact names one of them in its contract. The lab must give that panel access. One holder's waiver or settlement does not end the access that other holders' contracts require. All requests about one model go to the panel that received the first request. They join one open investigation, and at most one investigation started by holders is open for a model at a time. A closed investigation reopens only on evidence the panel did not have. The panel publishes its docket of pending requests. Audits under term (e) run separately.

(c) **Publication.** The panel publishes its findings: whether it found a secret loyalty, how confident it is, and its reasons in enough detail for others to judge them. It does not publish model weights, training data, or details that would help someone plant or trigger a hidden loyalty. Any court hearing a holder's claim receives the full record under seal. The lab cannot edit or delay the findings.

(d) **Remedy.** In each holder's contract the lab promises that once a finding of secret loyalty by any recommended panel stands, it will stop serving the model to anyone, and any model trained with that model's help, until the model is rebuilt from audited inputs. A finding stands when the panel publishes it. Every holder may sue, alone or with others, to enforce that promise. Only a party whose own contract carries the terms may sue. Because each holder enforces a promise made to it, no one outside the contract gains a right, yet the stop covers every user, and settling with one holder does not lift it. A standard clause that the contract creates no rights for third parties is consistent with this term. A claim to enforce the halt is excluded from arbitration and from any waiver of class or group cases, so consumer holders may sue together.

(e) **Audit of every frontier model.** The listed panels audit every training run that makes or changes a frontier-scale model, including any fine-tuning or variant made before the model is deployed or updated. A model is frontier-scale when it was trained with more than 10^26^ integer or floating-point operations, counting later fine-tuning, reinforcement learning and other changes, the line California and New York law use to define a frontier model (California 2025, New York 2025). A public random draw assigns each audited run to one of the listed panels, so the lab cannot choose its auditor. The panels also audit a random share of smaller runs, chosen by a random draw anyone can check. Randomness picks which smaller runs to audit, not which data to read. In an audited run the panel reviews in full the records of what data entered each training stage and who approved it (Kwon et al. 2026, §6.2). It checks all fine-tuning and reinforcement-learning data with automated tools, including reward models, graders and training environments. For pretraining, which is too large to read, it checks that the input list the lab deposited with the panel before training is what the run used (Choi, Shavit and Duvenaud 2023). That check cannot yet catch a few hundred poisoned documents, so a loyalty planted in pretraining can pass term (e). Approval records for each pretraining source narrow this gap but do not close it. The panel has the same access as in a requested audit and publishes which runs were selected and which audits are complete. A finding from these audits has the same effect under term (d) as one from a request.

### Appendix L. The contract studies in full

**Methods.** To see what audit rights buyers already have, I collected the published contracts of OpenAI, Anthropic, Google, Microsoft and xAI, plus the U.S. government's AI schedules. In 2025 the U.S. Department of Defense contracted with Anthropic, Google, OpenAI and xAI for frontier AI work (CDAO 2025), and OpenAI's and Anthropic's federal schedules are in my sample. Providers revise these terms often, so the collection holds 384 versions of 66 documents (Appendix A). A document is one contract, such as Google's cloud terms. A version is one revision of it.

**Study 1A: all 384 versions.** GPT-6.3 Astra first read each version and extracted supporting quotations. Claude then assigned codes for 22 fields from those readings, such as whether the buyer may audit, what an audit can reach and who sees the results. In a separate, blind pass, GPT-6.3 Astra coded the texts directly. The two sets of codes agreed on 92.5% of answers. Because the same model family read the contracts both times, that agreement shows repeatability, and my blind spot check as an attorney, which agreed with the codes on 46 of 48 pairs, tests accuracy (Appendix O). Google posts new dated versions far more often than the others. It supplies 62% of the versions but only 24% of the documents, so counting versions alone would make the results mostly about Google. I therefore also count each document once (Table A2). To test whether new documents explain trends over time, I also follow the six documents present in every year from 2022 to 2026 (Figure L1).

**Study 1B: four packages.** To see whether any existing right could reach training inputs in practice, I read four contract packages in full, including the addenda and schedules they pull in by reference, because that is where audit rights sit. They are OpenAI's and Anthropic's commercial terms and each company's U.S. federal schedule, chosen as the two leading labs and the government's own terms. Two models coded each package on 39 fields (κ = 0.625), and I reviewed the evidence as an attorney (Appendix B).

**Study 1C: consumers.** Term (d) deters a lab only if holders can reach a court. I took the 52 versions written for individual users, 48 of which govern consumers in the United States, and coded ten features of each dispute clause, such as whether the user must arbitrate, what relief an arbitrator may grant and whether the user gives up group cases. Every code rests on an exact quote, and a script confirmed all 1,048 quotes word for word. A blind second pass on 11 versions agreed on 105 of 110 codes, and a third pass under revised rules matched the final route codes on 20 of 20. All passes used the same model, so an attorney check of 58 coded statements, each against the one contract line it rests on, is planned.

**No buyer can check training inputs.**

**Study 1A.** Across 384 versions of 66 contract documents, I asked whether any lets the buyer audit what went into training. Both codings find none. Table L1 shows the result by the buyer the terms address.

![](figures/table2_buyer_types.png){width=6.5in}

::: {custom-style="FigCaption"}
**Table L1. What buyers get in 384 published AI contract versions, by the buyer the terms address.** Blue is good for the buyer, red is bad.
:::

- **No check of training inputs: 0 of 384 versions and 0 of 66 documents.** Only 38 versions (10%), from 9 of 66 documents, give the buyer any audit right, and none reaches training. Of the 38, 31 sit in standalone data processing terms, 6 in data clauses inside other terms, and 1 in Michigan's whole-contract audit. Michigan's only training promise keeps the State's data out of training without its permission, so its audit can check that promise but not what went into a training run. None of the 38 is in terms for individuals (34 business, 3 public sector, 1 education). In 3 of the 38, the buyer's own audit results become the provider's confidential information. In 34 more, the buyer may audit only under confidentiality controls, and Anthropic's terms let the buyer use results only to meet its own audit duties or confirm compliance. One has no confidentiality wording. None of the 38 expressly lets the buyer publish findings. Separately, a phrase search found 104 versions in 5 documents that bar or limit the buyer's own tests of the model or their publication, which is why the request term (a) protects a holder's tests.
- **Where a buyer may test, it often may not pick the tester.** Google's service terms (§7) read "Customer may conduct benchmark tests" through the November 20, 2025 version. From December 22, 2025 they read "Customer may itself (but may not permit a third party to)" conduct them, in all 24 versions from that date on. A buyer that cannot hand testing to an independent evaluator cannot support a shared investigation.
- **Bargaining power shows in the promise that comes back.** Individuals must cover the provider's losses in 85% of 52 versions. Business buyers grant that duty directly in 31% of 266 versions, and in 71% once duties carried over from a main agreement count, almost all in Google's service terms. Providers cover business buyers against claims in 74% of versions and individuals in none, and individuals must arbitrate far more often (44% to 48%, against 8% to 15%, across the two codings). Counting each document once narrows the gap but keeps its direction (Table A2). Study 1C asks what that arbitration means for a halt order.
- **The only promise about training choices comes from a federal schedule.** OpenAI's schedule ¶(j)(1)(ii) says, under a best-efforts standard, that the model "must not intentionally introduce or embed partisan or ideological judgments" through methods such as training data selection. It concerns what the model says, not who controls it, and no buyer can verify it.

**Study 1B.** I read the four OpenAI and Anthropic packages in full, with every addendum they pull in. Neither model nor my attorney review found a right to verify training inputs (Appendix B). The two federal schedules let the government test the deployed model, which is not an audit of training inputs.

**Study 1C.** None of the 48 U.S. consumer contract versions contains a promise to stop serving a secretly loyal model. Twenty-five require arbitration, and 20 of those limit arbitral relief to the individual consumer (Table L2). The Compact's remedy term (d) creates that right and opens the court. In 34 of the 48 the consumer gives up class actions and other group cases. Only 14 versions, all from Anthropic and Google, leave the courts open with no such waiver. Small claims courts, 30-day opt-outs and home courts in Europe exist in some versions, but none of them reaches an order that halts a model for every user. Business terms differ by lab. Anthropic's require arbitration but allow either side to seek equitable relief, Google's send most disputes to court, and OpenAI's and xAI's require arbitration. That is why the Compact's remedy term (d) takes halt claims out of arbitration and group waivers, so consumer holders whose own contracts carry the terms may sue together.

![](figures/table3_consumer_halt.png){width=6.5in}

::: {custom-style="FigCaption"}
**Table L2. Current U.S. consumer terms of each provider and what they leave open for a halt order.** *Share of all 48 U.S. consumer versions, 2020 to 2026. OpenAI's January 2026 terms also let a user reject a later change to the arbitration terms within 30 days, but the earlier arbitration terms then still apply. Blue leaves a court open to the consumer, red blocks or limits it, and grey means not addressed or not needed. Model-coded with every answer tied to a quoted line, not attorney-verified.
:::

**Contract terms changed fast, but not toward oversight.**

AI contract terms can change quickly, which suggests that negotiating for the Compact's terms is realistic, but no change so far has given buyers oversight of training. Figure L1 counts each contract document once a year. The share with an AI-specific promise, such as covering the buyer against claims over AI output or a promise about training, rose from none in 2022 to 47% in 2023 and has stayed near 45% since. Contracts that existed before AI changed too, not just new ones (Figure L1B). Over the same years, a buyer's right to audit stayed between 10% and 22%, and no contract in any year lets a buyer check what went into training. Part of what changed moves legal risk, as with coverage for AI output. Businesses also got a promise not to train on their data in about 4 in 10 business documents since 2024, while individuals almost never did. The Compact asks buyers to push that same process toward a term that gives them oversight.

![](figures/fig4_over_time_v2.png){width=6.5in}

::: {custom-style="FigCaption"}
**Figure L1. Share of AI contract documents with each buyer protection, by year.** A counts each document once a year, using its latest version that year. B follows the six documents present every year from 2022 to 2026, so new documents cannot explain the rise. All six are Google or Microsoft documents, and AI-specific promises among them rose from none to 4 of 6. C splits the express promise not to train on customer data by the audience the terms address. Hollow markers mark years with fewer than five documents. Markers that share a value in the same year are set side by side. The yearly counts are small. Model-coded, with an attorney spot check (Appendix O). No document in any year lets a buyer check training inputs.
:::

### Appendix M. Study 2 method and results in full

**Study 2** asks how often each design would turn a planted secret loyalty into a court order halting the model. It compares the Compact, with 10,000 holders, a cautious count because one lab's consumers alone number in the millions, to two designs in which a few large buyers negotiate the same five terms: three large buyers, and the largest buyer alone. No contract today gives any buyer these rights, so today's terms halt nothing.

Figure 3 follows 100 frontier models whose owner has planted a secret loyalty that shows in everyday use. In stage 1, the panel audits every frontier-scale model's training under term (e) and finds the loyalty with chance d. At least one holder must then sue, and a court must halt the model. Stage 2 covers the cases the audit missed. A holder must notice the loyalty in use and request an audit, the panel must admit the request and find the loyalty (chance d2, for a case its first audit missed), and then a holder must sue and a court must halt the model. Steps that each holder takes on its own (noticing, requesting and suing) grow more likely with more holders, because only one needs to act. For n holders that each act with chance p, the chance that at least one acts is 1 − (1 − p)ⁿ. Steps the panel or the court takes happen once, whatever the number of holders. Panel A of Figure 3 uses d = 0.7, for a loyalty planted in fine-tuning data. Panel B uses d = 0.1, for a loyalty planted through a few pretraining documents, which the pretraining check cannot yet catch (Section 3).

Before anyone sues, the owner can try to stop every holder. It buys off each holder with chance b, or b_big for the largest buyer, and one state order stops every holder at once with chance c_state. A suit needs at least one holder who is both free of a buy-off and willing to sue, so with n holders that each sue with chance u, a suit follows with chance (1 − c_state)[1 − (1 − (1 − b)u)ⁿ]. With thousands of holders, buying off or discouraging all of them is effectively impossible. For a loyalty that shows only in one narrow area, I cut each standard holder's chance of noticing by a factor of 1,000 and set the few large buyers' chance to zero, because the attacker aims where they do not work. Table C2 lists the middle values and their basis. Most are assumptions, and the buy-off values are chosen with no source. Figure 3 shows what those values imply, not measured rates.

I also scored 18 specific attacks, such as a captured panel or falsified inputs, against each design under fixed rules, and proposed a fix for each attack that got through (Appendices C and I).

Figure 3 shows two things drive the Compact's lead. Every design in this model shares the same investigation panel, so the audit in stage 1 finds the same secret loyalties for all of them. First, more holders mean more chances to notice what the audit misses. In Figure 3B, where the audit mostly fails, holders account for 41 of the Compact's 48 halts. Second, an owner can buy off or discourage a few buyers after a finding, but not 10,000 holders. Both drivers rest on chosen values (Appendix C), and without any buy-off the Compact still leads. Under today's contract terms no design halts any, because no buyer holds these rights.

If every holder shares the same blind spot, or the one who notices is bought off before filing, holder count adds nothing to finding the loyalty, and only the panel's own audits still work (Appendix C). Under fixed rules for 18 specific attacks, the four holder-driven terms (a) to (d) alone give the Compact a chance to expose 8 attacks by a narrow loyalty and a few large buyers none. With all five terms and the fixes in Appendix I, the panel's own audits do not depend on which holders notice, and they add a consequence for obstruction in one more attack. The panel's audits expose the same 15 in every design. The designs still differ in what holders find after the audit misses, and in whether a halt follows (Figure 3).

### Appendix N. Discussion and future work in full

Each weakness the tests found has a proposed fix and a test (Appendix I).

**Labs will not agree.** Labs have changed their terms quickly when buyers asked. The share of contracts with an AI-specific promise went from none in 2022 to 47% in 2023, and businesses got promises not to train on their data (Section 2). Labs already accept audit rights for data, in 38 contracts. **Fix:** start with buyers whose terms labs already negotiate, such as governments and cooperative purchasing groups, and let a lab that adopts the terms advertise how many holders can check it. **Test:** offer a model clause to one purchasing group.

**The training corpus is too large to check.** The investigation panel does not read the corpus. It checks provenance records and the deposited input list, scans the much smaller post-training data in full, and uses a proof-of-training-data check for pretraining (term e). A loyalty planted through a few pretraining documents can still slip through, which is why holders matter most there (Figure 3B). **Fix:** an approval record for each pretraining source. **Test:** plant a loyalty with a few hundred documents in a small model and see whether the records or the scan find it.

**Buyers care about privacy, not power.** A buyer does not need to care about concentration of power to want these terms. A model that secretly serves its owner's agenda is a defect in what the buyer pays for, so the terms read as product integrity, next to the data audit rights buyers already ask for. Consumers become holders when the terms are in their own consumer agreement. **Test:** ask procurement officers to rank a model-integrity term against privacy terms.

**Three committed buyers would be enough.** Three large buyers that adopt the five terms and pledge to sue on every finding would be a significant improvement over today, but many holders still do better. Three committed buyers halt 51 of 100 loyalties planted in fine-tuning data, against 65 for 10,000 holders, and 8 against 48 for a loyalty planted through a few pretraining documents, because three buyers rarely notice what the audit misses (Table C4). Even if three ordinary buyers reported missed cases as often as 10,000 holders, the Compact would still lead, 65 to 25 and 48 to 19, and three committed buyers with that reach would match it, which would still be a win. Their pledge is also one agreement, which an owner or a government can break through a deal, an acquisition or quiet pressure. **Fix:** large buyers lead, and many holders join. **Test:** a tabletop in which a red team with a fixed budget tries to stop a halt against each design.

**Limitations.** Study 2's values are assumptions. The audit's success rate rests loosely on fine-tuning evidence (Lamerton and Roger 2026), and the buy-off values have no source. A loyalty planted through a few pretraining documents may escape a full scan (Souly et al. 2025, Banerjee 2026). A court keeps discretion over a halt order, and no court has ruled on the carve-out from arbitration. Coordinated government orders in every country remain open. Appendix I gives each limitation's fix and test, along with the panel's funding and capture, the model-made codes, antitrust and adoption.

**Future work.**

Three experiments would replace the assumptions that matter most in Study 2 (Appendix C). The first gives the panel a holder's report of a loyalty its first audit missed and measures how often a follow-up check confirms it (d2), because for a loyalty planted in pretraining that chance moves the results more than any other. The second measures how often an audit of training inputs finds a planted secret loyalty, at several shares of poisoned data, including a few hundred documents in pretraining. The third has holders use a model with a planted loyalty for their own work, and records whether their work ever meets the loyalty and whether a holder who meets it recognizes it. The hackathon's model organisms make the last two practical now. One is a fine-tuned open model with a narrow secret loyalty that passes ordinary checks and shows mostly in longer conversations, and its released weights allow both measurements.

Four studies would test whether the Compact can be adopted and enforced. A cost study should estimate what one audit of a frontier-scale training run costs, to test whether philanthropy can fund term (e). An international legal study should identify which courts are most likely to enforce a contract claim to halt a model under the remedy term (d). A tabletop exercise should test what it costs an owner to stop a halt against three committed buyers and against 10,000 holders, which would also give the buy-off values a basis. A survey of procurement officers should find which buyers are most likely to ask for protection against concentration of power next to the privacy terms they already seek, and whether they would frame it as model integrity.

Three groups can act now:

1. **Procurement and supply chain associations.** Groups such as the Institute for Supply Management (ISM), the Association for Supply Chain Management (ASCM) and the Council of Supply Chain Management Professionals (CSCMP) can present the risks of concentrated power at their conferences and publish model contract terms for members.
2. **Labs.** Labs can accept the Compact's terms as a common standard that binds every adopting lab equally. OpenAI has called for a federal framework that includes independent audits (OpenAI 2026). Until one exists, the Compact provides that standard by contract.
3. **Auditors.** Auditors can build the capacity an investigation panel needs, such as reviewing provenance records, scanning post-training data in full and checking proof of training data, which goes well beyond the audits buyers ask for today.

### Appendix O. Second-model recode and attorney spot check

**Why.** The population codes came from two models. GPT-6.3 Astra read each text and quoted lines, and Claude assigned the codes. A model from a different family should check the three codes the paper rests on: whether the buyer can check training inputs, whether it has any audit right, and whether it may expressly publish audit findings.

**What ran.** For the first two fields, the check is the GPT-6.3 Astra run in Codex described in Appendix A. It read all 384 source texts directly, one fresh read-only session per text, from a written codebook and without the first codes. One record failed a quote check and one is an exact copy, so the comparison covers 383. That run had no field for publishing findings, and no model from a third family was available to me. For that field, a fresh Claude session read the audit and confidentiality clauses of all 41 versions that either coding marked as having an audit right, from the source texts only, without the earlier codes or readings. It shares a family with the coder but not with the first reader.

| Field | Versions compared | Agree | Yes, first codes | Yes, recheck | κ |
|---|---|---|---|---|---|
| Buyer can check training inputs (GPT-6.3 Astra) | 383 | 383 | 0 | 0 | Not defined, all No |
| Buyer has any audit right (GPT-6.3 Astra) | 383 | 380 | 38 | 41 | 0.96 |
| Buyer may expressly publish findings (fresh Claude session) | 38 | 38 | 0 | 0 | Not defined, all No |

::: {custom-style="FigCaption"}
**Table O1. Agreement on the three fields.** Cohen's κ needs at least one Yes. When both codings say No for every version, agreement is complete but κ cannot be computed.
:::

**Disagreements.** All three are federal texts that the recheck counted as an audit right and the first codes did not.

| Version | First codes | GPT-6.3 Astra | Fresh Claude session | Why they differ |
|---|---|---|---|---|
| GSAR deviation 552.239-7001, September 2026 | No | Yes, reaching the model | Yes | The recheck counted an audit trail of the deployed system, and the fresh session counted the government's right to run its own assessments of it. Neither reaches training |
| Proposed GSA AI terms | No | Yes, reaching the model | Yes | Same wording as above |
| Anthropic commercial terms for GSA Schedule buyers | No | Yes, reaching the model | No | The recheck counted logs of human access to government data. The fresh session read the government's benchmark testing as testing, not an audit |

::: {custom-style="FigCaption"}
**Table O2. Every disagreement on the three fields.** Under the paper's definition, logs of the deployed system and a right to test it are not an audit of the provider, so the count stays at 38. Counting all three would give 41, and none of the three reaches training inputs.
:::

**Confidentiality.** Of the 38 audit-right versions, the fresh session found 3 that make the buyer's audit results the provider's confidential information (OpenAI's two data processing addenda and its services agreement schedule), 34 that allow the audit only under confidentiality controls and 1 with no confidentiality wording (Takoma Park's Google Workspace contract). That matches the earlier count exactly.

**Attorney spot check.** I judged 48 claim-and-clause pairs from 30 versions drawn at random (seed 20261218). One version came from each of the 9 documents with a buyer audit right, asked about training inputs, any audit right and publishing, and 21 more versions were stratified by provider and asked about training inputs. I saw only the claim and a clause of about 80 words, not the codes. 12 claims stated the opposite of the code, and two planted control clauses clearly allowed a training-data audit. I agreed with the codes on 46 of 48 (96%, pooled κ = 0.87): 29 of 30 on training inputs, 9 of 9 on audit rights and 8 of 9 on publishing. I caught both controls and agreed on 11 of the 12 reversed claims. One scored pair, item 6, repeated the worked example at the top of the answer sheet, and excluding it gives 45 of 47 (95.7%). A κ for each question is not informative because the codes take one value within each question. On two Anthropic audit clauses (the data processing addendum and the K-12 terms) my notes called the negotiated scope unclear. Those notes came before my final reread, which found that the audit does not reach training inputs.

| Version | Field | Code | My answer | How the paper handles it |
|----------------|-----------|------|--------|------------------------------|
| Takoma Park, Google Workspace via SADA (2024) | Buyer may publish findings | No | Yes | The contract has no confidentiality wording, so nothing in it stops the buyer from publishing, though no clause grants that expressly. Study 1A says so. |
| Proposed GSA AI terms (draft) | Buyer can check training inputs | No | Yes | The clause lets the government test the deployed system. Under the paper's definition that is not a check of training inputs, so the code stays. The draft is not in force. |

::: {custom-style="FigCaption"}
**Table O3. The two differences in the attorney spot check.** Sample, key and scored answers are in spotcheck/.
:::

**Limit, fix and test for the spot check.** I am the author, so this is self-review, not an independent check. **Fix:** an independent attorney codes the same 48 pairs. **Test:** agreement and κ against both the codes and my answers.

**Limits, fix and test.** GPT-6.3 Astra did the first reading and the recheck, and Claude assigned the first codes and did the publishing check, so no field has been read by a third model family. **Fix:** a third model family codes the same three fields. **Test:** agreement and κ on the 41 audit-right versions and on a random sample of the rest.

## LLM Usage Statement

I used AI assistance for drafting, figure design, model coding of contracts, scoring code and simulated reviews. I am responsible for the analysis.
