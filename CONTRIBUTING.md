# Contributing to The "Pro Enough" Guide to Home & Car Maintenance

Thanks for helping make this guide better! It's written for first-time homeowners, renters, students, and everyday drivers, so every fix you send helps someone stay safer, smarter, and calmer around their house and vehicles.

## The quickest ways to help

- **Spotted a mistake but don't want to edit?** [Open an issue](../../issues/new/choose) and pick **Fact check**, **Typo or broken example**, or **Suggestion**. Quote the section number and the sentence.
- **Want to fix it yourself?** Send a pull request (below). Small, focused PRs get merged fastest.

## How to send a pull request

1. **Fork** this repository (the **Fork** button at the top right), or click the pencil icon on `pro-enough-home-car-maintenance-guide.md` to edit it right in your browser; GitHub makes the fork for you.
2. **Edit only `pro-enough-home-car-maintenance-guide.md`** (plus `code/maintenance_calc.py` or `figures/make_figures.py` if updating calculations or diagrams). The `.html` and `.pdf` are generated from the Markdown, and the maintainer rebuilds them after merging, so please don't edit or commit them directly.
3. **One topic per PR.** "Update NEC 80% example in §9" is easy to review; "assorted changes" isn't.
4. **Explain the why** in the PR description. For any safety or factual correction, link an authoritative source (NFPA, NEC, CPSC, NHTSA, EPA/DOE, SAE, ISO, API/ILSAC, or a vehicle manufacturer owner's manual).
5. Open the pull request against `main`. The maintainer reviews every change; nothing reaches `main` without a pull request.

## What makes a great change

- **Accuracy and safety first.** Safety boundaries (electrical Live-Dead-Live verification, jack stands before getting under a car, evacuating for gas odors, keeping hands off orange EV high-voltage cables) are non-negotiable. Cite NFPA, NEC, CPSC, NHTSA, EPA/DOE, SAE, or manufacturer manuals for technical changes, and run `python3 code/maintenance_calc.py` whenever numbers change.
- **Keep the voice.** Friendly, practical, zero gatekeeping, a little playful. Plain-English explanations beat jargon.
- **Keep the structure.** One `#` title; `## Part N:` and `## Appendix X:` headings; sections numbered `### N.` straight through the guide. If you add a term, add it to the glossary (Appendix B) in strict alphabetical order too.
- **Original words only.** Don't paste text from books, manuals, or blogs. Paraphrase in your own words and link the source in the PR.
- **Placeholder data only:** Never include real addresses, VINs, phone numbers, or personal secrets in examples.

Markdown features you can use: tables, fenced code with a language tag, callouts (`> [!TIP]`, `> [!NOTE]`, `> [!IMPORTANT]`, `> [!CAUTION]`, `> [!WARNING]`), `> **Try It Yourself (N mins):**` exercise boxes, and ` ```mermaid ` diagrams.

## License of contributions

This guide is licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). By submitting a pull request you agree that your contribution is licensed under CC BY-SA 4.0 as part of the guide, and that you have the right to contribute it.

## Code of conduct

Be kind and assume good intent. Critique the text, not the person. The maintainer may close or lock discussions that aren't respectful.

The latest edition of every guide in the series is at [proenough.com/guides](https://proenough.com/guides/).
