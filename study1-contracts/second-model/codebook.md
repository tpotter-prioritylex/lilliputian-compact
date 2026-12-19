# Codebook: 22 contract fields for the 384-record population check

Unit: one published text, identified by its packet file name without `.txt` (for example `an-service`). There are 384 packet files in `frontier-baseline/packets/`; `ms-gov-20251218` has the same text as `ms-gov-20251119`, so code both identically.

Code only what the text itself says. Do not use outside knowledge of the company, other versions, linked documents or law. Silence is "N" (or "silent"), not a finding that the term is absent from the real deal.

Values: `Y` = the text expressly provides it. `N` = the text does not provide it, or expressly excludes it. `U` = the text is genuinely ambiguous on this point (use sparingly). Every `Y`, and every non-default value of `cd_training` and `liability_cap`, needs evidence: a verbatim quote of 25 words or fewer plus its packet line number(s).

| Field | Values | Code it as follows |
| --- | --- | --- |
| doc | terms / product / dpa / policy / government / other | terms = main customer or service agreement; product = service-specific terms; dpa = data-processing addendum or privacy terms; policy = acceptable-use or usage policy; government = GSA schedule, procurement clause, council packet, agency amendment or guidance |
| cd_training | restricted / services_only / choice / permitted / silent / na | Supplier's use of the customer's own content or data to train, improve or develop models. restricted = express promise not to train, improve or develop models on it (by default, or only with the customer's opt-in). services_only = the text limits use of customer data to providing the services but does not mention training, improving or developing models. choice = training is on by default and the customer or user can opt out. permitted = supplier may use it to train, improve or develop with no stated choice. silent = no term on this. na = the document type makes it irrelevant (for example a pure use policy). |
| security | Y/N/U | Supplier commits to maintain security measures for customer data or services. |
| audit_reports | Y/N/U | Supplier gives the buyer third-party audit reports, certifications (SOC, ISO) or compliance reports. |
| buyer_audit | Y/N/U | The buyer, or its appointed auditor or regulator, may audit or inspect the supplier (records, processing, facilities, systems), of any scope. Receiving reports alone is not buyer_audit. |
| audit_scope | data / model / blank | Only if buyer_audit = Y. data = limited to personal-data processing, security or contract compliance. model = expressly reaches models, training, development or AI behavior. Otherwise leave blank. |
| eval_testing | Y/N/U | The buyer has a contractual right to test or evaluate the model's behavior (benchmarks, bias tests, red teaming, automated assessments). A permission to publish benchmarks counts. |
| ip_indemnity | Y/N/U | Supplier defends or indemnifies the buyer against third-party claims (usually intellectual property). |
| output_indemnity | Y/N/U | That supplier indemnity expressly covers AI outputs, generated content or training data. |
| buyer_indemnifies | Y/N/U | The buyer must defend or indemnify the supplier. |
| liability_cap | cap / disclaim / none | cap = supplier liability limited to an amount or fee-based formula. disclaim = supplier excludes essentially all liability or damages with no stated amount. none = no limitation in this text. |
| unilateral_change | Y/N/U | Supplier may change the terms without the buyer's signed consent (posting, notice, continued use = acceptance). |
| compelled_disclosure | Y/N/U | Supplier may disclose customer data or confidential information when required by law, court or government. |
| compelled_notice | Y/N/U | Supplier promises to notify the customer of such legal demands where lawful, or to resist or redirect them. |
| model_change_notice | Y/N/U | Supplier must give advance notice of material changes, deprecations or discontinuation of models or services. |
| impartiality | Y/N/U | Supplier expressly promises neutrality, no favoritism, no partisan or ideological bias, or no manipulation in model behavior. |
| training_integrity | Y/N/U | Supplier expressly promises (shall, will, must, commits, agrees, uses efforts to) something about how it trains or develops models: data-selection standards, not embedding hidden objectives, testing before release, development controls. A promise only about not using customer data is NOT this. A purely descriptive statement such as "we take measures to..." is N; put the quote in `notes`. |
| safety_conduct | Y/N/U | Supplier makes an AI-specific safety or responsible-AI commitment (safety testing, harm mitigation, responsible-AI standards, content or age safeguards) beyond data protection and generic security. Rules that only bind the user are N. |
| reach_beyond | Y/N/U | Supplier conduct duties expressly reach the supplier's internal systems, other customers' deployments, or successor models. |
| pre_run_check | Y/N/U | THIS buyer may verify training inputs or development approvals BEFORE a training or development run starts. Expected to be very rare. Testing a deployed model is not a pre-run check. |
| tpb_excluded | Y/N/U | The text expressly says there are no third-party beneficiaries. |
| arbitration | Y/N/U | Disputes go to mandatory arbitration. |

Extra output keys: `id`, `ev` (object mapping each field coded Y or non-default to "quote | L<line>"), `notes` (optional, one short sentence), `coverage` ("full" if you read every line, otherwise "partial" with the reason).
