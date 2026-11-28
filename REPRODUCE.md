# How this repository was made (Mozambique)

This file is written by the build on 2026-11-06, the day the source data was retrieved.

## Sources

| Source | Address | Retrieved | Licence |
| --- | --- | --- | --- |
| Assembleia da República: Constituição da República (2004, as approved) | <https://www.parlamento.mz/wp-content/uploads/2022/06/Constituicao-da-Republica.pdf> | 2026-10-28 | No licence stated (Assembleia da República) |
| Assembleia da República, Secretariado-Geral: Legislação Básica (2022) | <https://www.parlamento.mz/wp-content/uploads/2022/08/Legislacao_Basica.pdf> | 2026-10-28 | No licence stated (Assembleia da República) |
| Conselho Constitucional: Historial | <https://cconstitucional.org.mz/historial/> | 2026-10-28 | No licence stated |
| WIPO Lex: Constitution of the Republic of Mozambique (details 21389) | <https://www.wipo.int/wipolex/en/legislation/details/21389> | 2026-10-28 | WIPO Lex terms of use |
| Boletim da República, I Série, n.º 165, 2.º suplemento (25 Aug 2023): Lei n.º 13/2023 | <https://faolex.fao.org/docs/pdf/moz221728.pdf> | 2026-10-30 | Official text of the Imprensa Nacional de Moçambique; copy held by FAOLEX (FAO) |
| Boletim da República, I Série, n.º 99 (25 May 2022): Decreto-Lei n.º 1/2022 (Código Comercial) | <https://bancomoc.mz/media/q4kh3wop/decreto-lei-1-2022_25-de-maio_código-comercial.pdf> | 2026-10-30 | Official text of the Imprensa Nacional de Moçambique; copy published by the Banco de Moçambique |
| Conselho Constitucional: Boletim da República, I Série n.º 46, suplemento, 16 November 2007 | <https://cconstitucional.org.mz/wp-content/uploads/2023/12/Lei26-2007de16deNovembroalteraoartigo304daConstituicaodaRepublica.pdf> | 2026-11-03 | Official legislative text: Lei n.º 9/2022, article 7(1)(a). |

Every word of law in this repository comes from these sources. Lexifina reads them and records each act's dated versions, and the laws that made each change, in one corpus file. This repository is built from that file.

## What is in it

| Act | Title | Versions | Span |
| --- | --- | ---: | --- |
| `constituicao` | Constituição da República de Moçambique | 3 | 2005-01-21 to 2018-06-12 |
| `lei-do-trabalho` | Lei do Trabalho (Lei n.º 13/2023, de 25 de Agosto) | 1 | 2024-02-21 to 2024-02-21 |
| `codigo-comercial` | Código Comercial (Decreto-Lei n.º 1/2022, de 25 de Maio) | 1 | 2022-09-22 to 2022-09-22 |

The build made 6 commits:

| Commits | Kind |
| ---: | --- |
| 3 | first version of an act |
| 1 | one law on its in-force day |
| 0 | changes no amendment note explains, credited to the publisher |

Other counts:
- 0 commits on the branch `futuro`: laws not yet in force on 2026-11-06.
- 0 commits dated 1 January 1970: in force before 1970, with the real day in their `In-force` trailer.
- 5 laws in the record.
- 8 tags.

## Dates

Each commit is dated at noon (Africa/Maputo) on the day the change took effect. The other dates, enacted and published, are trailers.

When an act gives no date of its own and its text is complete and says nothing about commencement, the statutory default applies if it was published in the Boletim da República on or after 23 April 2003: Lei n.º 6/2003 (18 April), art. 1 n.º 1, "As leis aprovadas pela Assembleia da República e todos os demais diplomas legais entram em vigor quinze dias após a sua publicação em Boletim da República, salvo se neles se fixar outra data" (wording as quoted in Acórdão n.º 01/CC/2013 of the Conselho Constitucional); the commit says so in `In-force-basis:`. Earlier silent acts stay held. Each law that states its own commencement is dated by it.

## How the history is built

`tools/build.py` turns the corpus into this history in one pass: one commit per law, on the day it took effect. The same corpus always gives the same commit hashes. `tools/check_repo.py` reads every version back from git and compares it with the corpus. `tools/on.py` shows the law as it stood on any date. The corpus format is described in `tools/SCHEMA.md`.

- Corpus: sha256 `3c84c5e8f8f3dcc45818c78dcdc882d545e817996fc49a44b21a68f00781fe52` (1673756 bytes).
- Builder blob hashes (`git hash-object`): `build.py` `3024ff164c261807dfc4d5b7b1b4a2cde4357da1`, `check.py` `5d719354ea4c62d240c93d2cae446307d81d9e81`, `on.py` `aff48cf1b68d50c7ba8f399ca32261871c301824`.
- Python 3.14.4; git version 2.53.0.

## Checks

5 versions of 3 acts read back from git on the day each took effect and on the day before: 0 mismatches. Trailers: 0 commits whose trailers git cannot parse. Health: 0 merge commits on main, 0 commit dates that go backwards, 0 commits dated after the build.

No second build of this corpus has been compared yet.

## Decisions made by hand

- Only born-digital PDFs with a text layer are read; scanned Boletim da República issues and scanned PDFs are left out and named (no OCR).
- Text normalisation: NBSP and runs of spaces collapsed, curly quotes to straight, en and em dashes to "-", page numbers and running footers dropped, lines joined into paragraphs (blank-line separated in the 2004 PDF; in the 2022 compilation a wrapped line ends in a space and a new item starts with its number or letter).
- Units: the preamble and one file per article (art-NNN), the article heading on the first line. Title, chapter and section headings and the closing approval and signature formula are not units.
- CRM v1 from 2005-01-21 (Conselho Constitucional, Historial; WIPO Lex), the 2004 text from the Assembleia da República PDF, credited to the Constitution as approved on 2004-11-16.
- CRM v2 from 2018-06-12 (WIPO Lex: Lei n.º 1/2018 published and in force on 12 June 2018), the revised text from the Assembleia da República compilation "Legislação Básica" (2022). Lei n.º 1/2018 republished the whole text (its art. 304(2) of the new text), so every provision that differs is credited to it, including articles that differ only because the revision renumbered them.
- LEFT OUT, Lei n.º 26/2007 (16 Nov 2007, alters art. 304 of the 2004 text, "Assembleias provinciais"): the only copy found is an image scan (Conselho Constitucional), so its wording is unknown and no version shows it. From 2007 until 2018 art-304 therefore reads as in 2004. The 2018 revision has no counterpart of that article (art. 304 of the 2018 text is "Alterações constitucionais"), so the 2018 commit is right for the text it produces.
- LEFT OUT, the 2023 revision of art. 311(3) (approved by the Assembleia da República on 3 Aug 2023 and promulgated on 4 Aug 2023, per Centro de Integridade Pública): no law number, Boletim da República issue or text-layer copy was found. So the record ends with the 2018 text: art. 311 still reads as before that revision, and the last version here is not today's text.
- The official republication of 2018 (BR I Série n.º 115, 2.º suplemento, 12 Jun 2018) was found only as a scan with an automatic OCR layer (FAOLEX), so it is not used.
- Lei do Trabalho: one version, the law as published (BR I Série n.º 165, 2.º suplemento, 25 Aug 2023), credited to Lei n.º 13/2023 and dated 2024-02-21: art. 274 puts it in force 180 days after publication, and the 180th day counted from the day after publication is 21 Feb 2024. No later amendment is applied: the record holds the text as enacted.
- Lei do Trabalho: the preamble, one file per article (art-NNN) and the glossary annex (anexo); chapter, section and subsection headings, the glossary's letter headings and the closing approval, promulgation and signature formula are not units.
- Código Comercial: one version, Decreto-Lei n.º 1/2022 and its annexed Code as published (BR I Série n.º 99, 25 May 2022), credited to the decree-law and dated 2022-09-22: its art. 8 puts it in force 120 days after publication, and the 120th day counted from the day after publication is 22 Sep 2022. No later amendment is applied: the record holds the text as enacted.
- Código Comercial: the decree-law's preamble and articles (dl-art-NNN) and one file per article of the Code (art-NNN); book, title, chapter and section headings and the approval and signature formula are not units.
- CRM v1 from 2005-01-21 (Conselho Constitucional, Historial; WIPO Lex), the 2004 text from the Assembleia da República PDF, credited to the Constitution as approved on 2004-11-16.
- CRM v2 from 2018-06-12 (WIPO Lex: Lei n.º 1/2018 published and in force on 12 June 2018), the revised text from the Assembleia da República compilation "Legislação Básica" (2022). Lei n.º 1/2018 republished the whole text (its art. 304(2) of the new text), so every provision that differs is credited to it, including articles that differ only because the revision renumbered them.
- LEFT OUT, the 2023 revision of art. 311(3) (approved by the Assembleia da República on 3 Aug 2023 and promulgated on 4 Aug 2023, per Centro de Integridade Pública): no law number, Boletim da República issue or text-layer copy was found. So the record ends with the 2018 text: art. 311 still reads as before that revision, and the last version here is not today's text.
- The official republication of 2018 (BR I Série n.º 115, 2.º suplemento, 12 Jun 2018) was found only as a scan with an automatic OCR layer (FAOLEX), so it is not used.
- Historical backfill: this part replaces the complete Constitution record while preserving its previously sourced 2005 and 2018 versions byte for byte. Only the 2007 version is added.
- In-force basis for 2007-11-16: Lei n.º 26/2007 article 2 says it enters into force on publication; the gazette masthead states 16 November 2007.
- OCR: the 2007 replacement article was extracted from the official full-page scan and checked word for word against that entire page; the earlier no-OCR limitation remains applicable only to earlier inputs.
- The 2007 PDF contains one whole-page scan and no separate normative image, table or formula inside the replacement article. Whole-page scan OCR follows D8; inline normative source images 0, referenced 0, omitted 0.
- The 2023 revision remains absent from this record. The replacement article is applied from 16 November 2007 until the existing 2018 republication.

## What AI did and did not do

The scripts that read the sources and build this repository were written by Claude Code running Claude Opus 5.5 (`claude-opus-5-5`) under Lexifina's direction.

No model wrote, translated or corrected legal text. No model runs at build time. Every word of law in this repository comes from the official sources above.

The commit messages are written by `build.py` from the source data.

Model use at data-build time:
- Claude Code with Claude Opus 5.5 (claude-opus-5-5) wrote Lexifina's code and chose the sources. No model wrote or altered legal text, and no model runs at build time.
- GPT-6 selected the official source, wrote extraction and verification code, and compared the OCR output with the full-page scan. No model-generated legal wording is used.

## Laws, decrees and other acts (runner, from 2026-11-27)

Built by `scripts/mozambique-law/runner/` (mz_fetch.py, mz_text.py, mz_build.py, mz_docs.py):

1. `mz_fetch.py` reads FAOLEX's public sitemaps for Mozambican records and their PDFs, the PDF media of the
   Assembleia da República and the Conselho Constitucional (WordPress), and single gazette PDFs in `extra_urls.txt`,
   one request in flight per host about a second apart.
2. `mz_build.py` reads each PDF's own text layer (no OCR), finds the act by its heading in the Boletim da República
   issue (type, number and year), splits it into articles, and dates it from the act's own entry-into-force clause
   ("na data da sua publicação", "30 dias após a data da sua publicação", ...) counted from the issue's date. An act
   with no such clause, no issue date, or no text layer is held, not guessed. FAOLEX English translations are not used.
3. Each act is one commit, as published, dated noon Africa/Maputo on its in-force day (pre-1970 days are stamped
   1970-01-01 with the real day in the subject and In-force), with In-force, In-force-basis, Published, Gazette,
   Source, Source-status and Text-source trailers. Commits are appended; corrections are later `Kind: correction`
   commits.
