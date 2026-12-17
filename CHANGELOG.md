# Changelog

All notable changes to the Wikidata–LiGre linkset are listed here. Releases follow
[semantic versioning](https://semver.org/).

## [Unreleased]

## [0.2.0] - 2026-12-17

### Added
- When several lexemes match the same LiGre lemma, the lexeme whose lemma is
  the label of that lemma is linked; the others stay `shared`. Without this,
  a spelling variant that LiGre has as a written representation (ξυγγράφω next
  to συγγράφω) would drop the link of the usual spelling.
- A snapshot of the gender (`P5185`) and the Strong's numbers (`P11416`) of the
  lexemes (`data/wikidata_grc_properties.tsv`, retrieved on 2026-12-15). The
  pipeline compares the gender of the linked nouns with LiGre and lists the
  disagreements in `review/gender_disagreements.tsv`, and counts the LiGre
  lemmas linked to a lexeme with a Strong's number (2,163).
- The review of the 56 gender disagreements against LSJ, made with LiGre 0.11.0
  (`review/decisions_gender.tsv`): LiGre was right in 41, Wikidata in 11, LSJ
  gives both genders in 3, and one was not a noun. The corrections are in
  LiGre 0.12.0; 44 disagreements remain (5,888 of 5,932 linked nouns agree).
- The manual review of two random samples of 100 (`review/sample_links.tsv`,
  `review/sample_unmatched.tsv`).
- `quickstatements/ligre_lemma_ids.tsv`: the LiGre lemma id of every linked
  lexeme, as commands to add them to Wikidata with the property LiGre lemma ID
  (`P15058`).
- The DOI of the releases on Zenodo.

### Changed
- The linkset is made from LiGre Lemma Bank 0.12.0 instead of 0.9.0, with the
  same snapshot of Wikidata (2026-11-13): 9,931 links instead of 9,884. 48
  lexemes are newly linked, mostly to lemmas added from the review of Wikidata
  lexemes (LiGre 0.11.0) and to the adjectives added in 0.12.0 (Αἰγύπτιος,
  Θεσσαλός). One link is removed: the noun lexeme Ἱσπανός (L1108779), as LiGre
  0.12.0 has Ἱσπανός as an adjective; the adjective lexeme L1113297 is linked
  to it instead.
- The lemma bank is read from `../ligre_lemmabank`.

## [0.1.0] - 2026-12-11

### Added
- The Wikidata–LiGre linkset (`ttl/Wikidata_LiGre.ttl`): 9,884 of the 11,628
  Ancient Greek lexemes of Wikidata (85%) linked to their lemma in LiGre Lemma
  Bank 0.9.0 with `ontolex:canonicalForm`, for every lexeme whose lemma and
  lexical category match exactly one LiGre lemma that no other lexeme matches.
  Its description states the LiGre version it was matched against. With its
  description (`void:Linkset`) as part of the LiGre Knowledge Base, also on its
  own in `ttl/Wikidata_LiGre_description.ttl`. The data is dedicated to the
  public domain under CC0 1.0, like Wikidata; the code is licensed under MIT.
- The snapshot of the Ancient Greek lexemes of Wikidata it is made from
  (`data/wikidata_grc_lexemes.tsv`, retrieved on 2026-11-13).
- The review file `review/unmatched.tsv`: the lexemes that are not linked, and
  why.
