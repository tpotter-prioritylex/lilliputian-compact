# Study 1C codebook v2: halt codes split by region, with incorporated terms resolved

This replaces the single halt_by_individual code. Code two fields per record.

halt_us: what a person living in the United States can do, under this version, to ask a court to halt the model for everyone. Pick one:
- "court-open": no arbitration for US users; the person may sue in a court.
- "court-for-public-injunction-after-arbitration": US users must arbitrate, but the text itself sends any request for public injunctive relief to a court (after arbitration of other claims).
- "court-for-public-injunction-only-if-waiver-void": US users must arbitrate; public injunctive relief is barred or limited, and a court hears it only if a court first holds the waiver or bar unenforceable.
- "arbitration-individual-relief-only": US users must arbitrate; relief is limited to the individual; no route to public injunctive relief is stated.
- "arbitration-unclear-scope": US users must arbitrate; the text does not say whether relief beyond the individual is possible or who decides it.
- "not-applicable": the version applies only to users outside the US.
- "not-a-contract": the text summarizes changes to another document and does not itself bind anyone.

halt_europe: what a consumer living in the EEA, UK or Switzerland can do. Pick one:
- "home-courts": the text lets them sue in the courts where they live, with no arbitration.
- "provider-home-courts": no arbitration, but exclusive courts in one named country that may not be theirs (e.g. Ireland).
- "arbitration": they are bound by the same arbitration clause as everyone else.
- "not-addressed": the text says nothing about these users (for example, a US country version).
- "not-a-contract": as above.

Incorporated terms. If the version has no dispute terms of its own but says that another agreement applies (for example "you're also agreeing to the Microsoft Services Agreement" or "you must accept the Google Terms of Service"), code the EFFECTIVE result by reading the incorporated agreement's version in force at the same date, and set effective_source to that record_id. If you cannot find it, code what the version itself says and set effective_source to "own text only". A version that drops a notice about arbitration still carries the incorporated agreement's arbitration clause if it still incorporates that agreement.

For each record give: record_id, halt_us, halt_europe, effective_source, evidence (list of {record_id_of_text, line, quote}) with exact verbatim substrings, and a one-sentence note.
