# Carta Africana dos Direitos Humanos e dos Povos

Reference text: an international instrument named by the Constitution (Artigo 43: os direitos fundamentais são interpretados de harmonia com a Carta Africana dos Direitos do Homem e dos Povos). It is not this state's own
legislation; it is held here because the Constitution relies on it.

- Instrument: Organisation of African Unity (now African Union); adopted at Nairobi on 27 June 1981, in force 21 October 1986.
- Text: the Portuguese text published by the African Commission on Human and Peoples' Rights (achpr.au.int), the treaty body the Charter establishes,
  <https://achpr.au.int/pt/charter/carta-africana-dos-direitos-humanos-e-dos-povos>, retrieved 2026-12-10; sha256 of the page `77f92034767628fb770b5c2bf7ea37a40a19f8f4d9ad5e6a7b3fd602806054af`.
- Files: `preamble.md`, `art-001.md` to `art-068.md` (one per article, one paragraph per
  line of the source), `closing.md` where the text has a closing clause, and `structure.md` (the part and chapter
  headings, each with the article it precedes). Every line written was checked against the page (164/164).
- Reproduce: `python -X utf8 tools/constitution/intl_texts.py achpr pt --repo .`
