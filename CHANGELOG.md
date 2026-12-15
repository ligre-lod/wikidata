# Changelog

All notable changes to the Wikidata–LiGre linkset are listed here. Releases follow
[semantic versioning](https://semver.org/).

## [Unreleased]

### Added
- A snapshot of the gender (`P5185`) and the Strong's numbers (`P11416`) of the
  lexemes (`data/wikidata_grc_properties.tsv`, retrieved on 2026-12-15), apart
  from the snapshot of the lexemes, so the linkset is unchanged. The pipeline
  compares the gender of the linked nouns with LiGre (5,846 of 5,902 agree),
  lists the 56 disagreements in `review/gender_disagreements.tsv` for review in
  `review/decisions_gender.tsv`, and counts the LiGre lemmas linked to a lexeme
  with a Strong's number (2,158).
- The manual review of two random samples of 100 (`review/sample_links.tsv`,
  `review/sample_unmatched.tsv`).
- `quickstatements/ligre_lemma_ids.tsv`: the LiGre lemma id of every linked
  lexeme, as commands to add them to Wikidata with the property LiGre lemma ID
  (`P15058`).
- The DOI of the releases on Zenodo.

### Changed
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
