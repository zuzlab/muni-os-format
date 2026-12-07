# For issuers and municipal advisors

*Draft guidance. It has not been reviewed by legal counsel and is not legal advice.*

## What you would publish

One data file (the companion) for one official statement, posted beside it, printed at the back of it, or embedded in the PDF as an attached file. It is intended to restate selected terms already in the OS, and says which page each came from. Some entries summarize the OS in new words, such as the purpose of the bonds, so they still need careful review.

## Who does what

| Step | Typically |
| --- | --- |
| Prepare the companion from the OS | Municipal advisor, underwriter, or issuer staff |
| Check it against the OS, page by page | Someone other than the preparer |
| Run the [automated check](../schema/README.md) | Whoever has the technical help to do it |
| Approve the [notice](#the-notice), and decide whether and how to publish | Issuer, with counsel |

The automated check finds structural mistakes, broken page references, and maturities that don't add to par. It **cannot** tell whether a value was copied correctly. A person has to do that.

If you include the companion in the OS, all of these steps must be on the deal timeline and finished before the OS is finalized. The preparer records who prepared it, its revision number and date, and whether you approved it.

## Preliminary and final statements

Make a separate companion for each. Terms that are estimated in a preliminary OS should be marked `estimated`. Do not overwrite the preliminary companion with final terms.

## The notice

Every companion begins with a `notice`. This is **suggested wording that counsel has not reviewed**. Replace or extend it as your counsel advises.

> This companion summarizes selected information from an official statement and is provided for convenience only. It is not the official statement or a legal document, does not amend either, and is not an offer to sell or a solicitation of an offer to buy any security. It is intended only to restate information in the official statement, but some entries summarize that information in different words. It may be incomplete or contain errors, and its accuracy and completeness are not guaranteed. If it differs from the official statement or the governing legal documents, those documents control. Investors should read the entire official statement before making an investment decision.

A notice helps readers understand what they are looking at. Do not assume it removes responsibility for errors.

## Questions to settle with counsel first

- Could the companion be treated as part of your disclosure, with the securities-law responsibility that carries? SEC staff have said that [antifraud provisions apply to any issuer statement reasonably expected to reach investors](https://www.sec.gov/rules-regulations/staff-guidance/staff-legal-bulletins/application-antifraud-provisions-staff-legal-bulletin-21).
- Is the suggested [notice](#the-notice) adequate? What should it add or remove?
- Some entries summarize the OS in new words rather than quoting it. Could a reader rely on those summaries, and who is responsible if one is inaccurate?
- If it is included in the OS, printed or embedded, is it part of the OS? Can it be described as a convenience summary that does not control?
- If included, do the issuer's certifications, bond counsel's and disclosure counsel's statements, and the underwriter's review cover it or exclude it?
- If included in a preliminary OS, how should it be treated when terms change?
- Is a different notice or process needed for a companion posted separately, or prepared after the OS is final?
- Where will it be posted, and how will errors be corrected? Each correction gets a new revision number.
- Should the companion record your approval (`issuerApproved`), and who may give it?
- Do you have the right to republish CUSIP numbers in it? CUSIP data is licensed. The field is optional.

## Publishing

There is no required location. You can use any of these, or more than one:

**Printed at the back of the OS**
- Add it as the last appendix, for example "Machine-Readable Companion". Adding it at the end keeps the page numbers it cites unchanged; check them after final assembly.
- Print the notice in plain language above the data.
- Include the data as selectable text, not as a picture. Before filing, copy it out of the PDF and run the [check](../schema/README.md) on the copy, since page headers and line breaks can corrupt it.
- Mark the OS as the file that contains the companion (`includesCompanion`). The EMMA address isn't known until filing, so a web link isn't needed.

**Embedded in the OS PDF as an attached file**

A PDF can carry other files inside it, the way an email carries attachments. European e-invoice formats such as [Factur-X](https://fnfe-mpe.org/factur-x/) work this way: the invoice is readable on the page, and the same data travels inside the PDF as a file.

- Attach `companion.json` to the final OS PDF. Adobe Acrobat and free tools such as [qpdf](https://qpdf.readthedocs.io/) can do this.
- Add a short last appendix with the notice and a sentence saying the companion is attached to this PDF. A readable table of key terms is optional.
- Software reads the file exactly as written, so there is nothing to copy out of the page and no risk of line breaks corrupting it.
- We have not yet confirmed that EMMA keeps attached files. If it does not, post the companion separately as well.

**Posted as a separate file**
- Link to the OS on [EMMA](https://emma.msrb.org/). You may also keep a copy of the OS beside the companion, so the two stay readable together.
- Name it after the OS file: `P11757175.companion.json` for `P11757175.pdf`.
- One option is to post both on your investor relations page, with the companion linked next to the OS as "Machine-readable companion (JSON)".
- When you correct it, keep the same file name so links still work, and increase the revision number. See [file names](../spec/README.md#file-names-and-finding-a-companion).

We would like to hear what would work for you.
