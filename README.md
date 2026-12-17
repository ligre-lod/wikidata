# Wikidata to LiGre

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25095566.svg)](https://doi.org/10.5281/zenodo.25095566)

[Wikidata](https://www.wikidata.org/) has about 11,600 lexemes for Ancient Greek (`dct:language wd:Q35497`), most of
them with a link to the [LSJ Wiki](https://lsj.gr/) (`P11750`). This repository links them to lemmas of the LiGre
Lemma Bank, and lists the ones it cannot link.

## Running

```bash
uv run wikidata-to-ligre
```

It reads the LiGre lemma bank from a local copy and the Wikidata lexemes from the snapshot in `data/`, and writes:

| File | Content |
|---|---|
| `ttl/Wikidata_LiGre.ttl` | the linkset: every lexeme that matches one LiGre lemma, linked to that lemma, with the description of the linkset |
| `ttl/Wikidata_LiGre_description.ttl` | the description of the linkset on its own |
| `review/unmatched.tsv` | the lexemes that are not linked |
| `quickstatements/ligre_lemma_ids.tsv` | the LiGre lemma id of every linked lexeme, as commands for QuickStatements (see *Links on Wikidata*) |
| `review/gender_disagreements.tsv` | the linked nouns whose gender differs between LiGre and Wikidata (see *Gender and Strong's numbers*) |

It prints how many lexemes it checked, how many it linked, and why the others are not linked, and then how many
linked nouns agree in gender and how many LiGre lemmas are linked to a lexeme with a Strong's number.

| Option | Default |
|---|---|
| `--ligre` | the lemma bank dump in `../ligre_lemmabank/ttl/ligre_lemmabank.ttl` |
| `--data-dir` | `data/`, which holds the snapshot of the Wikidata lexemes |
| `--review-dir` | `review/` |
| `--output-dir` | `ttl/` |
| `--quickstatements-dir` | `quickstatements/` |
| `--refresh` | download the lexemes from the Wikidata Query Service again instead of using the snapshot |
| `--refresh-properties` | download the gender and Strong's numbers of the lexemes again instead of using their snapshot |

## Wikidata snapshot

Wikidata changes every day, so the lexemes are read from a snapshot, which makes a run reproducible.
`data/wikidata_grc_lexemes.tsv` has one row per lexeme: its id (`L…`), its Ancient Greek lemma (`grc`, in Unicode
NFC; several are separated by ` | `), its lexical category (a Wikidata item) and its LSJ Wiki ids.
`data/wikidata_grc_lexemes.retrieved` holds the date of the download, which the description of the linkset
states. The snapshot is downloaded when it is missing or with `--refresh`.

## Gender and Strong's numbers

The gender (`P5185`) and the Strong's numbers (`P11416`) of the lexemes are read from a second snapshot,
`data/wikidata_grc_properties.tsv` (one row per lexeme that has either: its id, its genders and its Strong's
numbers), with its date in `data/wikidata_grc_properties.retrieved`. It is separate from the snapshot of the
lexemes, so that adding it did not change the linkset; it is downloaded when it is missing or with
`--refresh-properties`. They play no part in the linking.

For every linked noun with one gender in LiGre and one in Wikidata, the pipeline compares the two and writes the
disagreements to `review/gender_disagreements.tsv` (lemma, lexeme, LiGre id, both genders and a Logeion link).
Like the review of PapyGreek, each disagreement is checked by hand against LSJ in `review/decisions_gender.tsv`,
which the pipeline never writes: `decision` is `ligre` (LiGre is right), `wikidata` (Wikidata is right, LiGre is
corrected to `new_gender`), `both` (LSJ gives both genders), `pos` (LiGre's part of speech is wrong: the word is
not a noun) or `unsure`, with a `note`; `lsj_head` holds the start
of the LSJ entry. Corrections to LiGre go into a correction file of the lemma bank.

## How the lexemes are matched

A lexeme matches a LiGre lemma when its lemma is the `ontolex:writtenRep` of that LiGre lemma (both in Unicode NFC)
and its lexical category is the part of speech of that LiGre lemma. Deprecated LiGre lemmas (`owl:deprecated true`)
are left out. The lexical categories map to LiGre's parts of speech as follows; prefixes and suffixes match no
LiGre lemma.

| Wikidata | LiGre |
|---|---|
| noun (`Q1084`), indeclinable noun (`Q66364639`) | `lila:noun` |
| proper noun (`Q147276`) | `lila:proper_noun` |
| adjective (`Q34698`) | `lila:adjective` |
| verb (`Q24905`) | `lila:verb` |
| adverb (`Q380057`) | `lila:adverb` |
| preposition (`Q4833830`) | `lila:adposition` |
| coordinating conjunction (`Q28833099`) | `lila:coordinating_conjunction` |

A lexeme is linked when it matches exactly one LiGre lemma and no other lexeme matches that LiGre lemma, so that the
links are one-to-one. When several lexemes match the same LiGre lemma, because Wikidata has a spelling variant as a
lexeme of its own (ξυγγράφω next to συγγράφω) and LiGre has it as a written representation, the lexeme whose lemma is
the label (`rdfs:label`) of the LiGre lemma is linked, if there is exactly one; the others are `shared`.

### Decisions on unmatched lexemes

From the review of a sample of the unmatched lexemes (`review/sample_unmatched.tsv`, see *Manual review of samples*). How LiGre models each case is
set out in *Which action to use* in `data/corrections/README.md` of the lemma bank.

- **Spelling variants of a lexeme that is already linked** (ξυγγράφω next to συγγράφω, which Wikidata has as two
  lexemes): the variant becomes a written representation of the LiGre lemma, but the variant lexeme is not linked.
  The links stay one-to-one, and `P15058` has a distinct-values constraint on Wikidata. Once the variant is a
  written representation, both lexemes match the same lemma: the matcher links the lexeme whose lemma is the label
  of the LiGre lemma and lists the other as `shared` (see *How the lexemes are matched*).
- **Spelling variants without a lexeme for the usual spelling** (ἀφραδίη, ἀγαθοποιΐα): the variant becomes a
  written representation of the LiGre lemma, after which the lexeme matches as usual.
- **Pronominal adjectives** (πόσος): Wikidata gives them as adjectives, LiGre as `DET` (as LiLa does for
  *quantus*). The mapping of the lexical categories should let a Wikidata adjective match a LiGre `DET`.
- **Capitalisation**: matching stays case-sensitive, since a capital can mark another word (Δελφίς, *Delphian*;
  δελφίς, *dolphin*) and Wikidata gives most names as nouns, so that matching without case would link Βίβλος (the
  city) to βίβλος (*book*). Where the two are the same lemma (βακχεία, μάγος), the lowercase or capitalised form
  becomes a written representation of the LiGre lemma, after which the lexeme matches as usual.
- **Proper names and ethnonyms**: Wikidata mostly gives them as nouns (`Q1084`), not as proper nouns. Once LiGre
  has proper names (`PROPN`), a Wikidata noun should also match a LiGre `PROPN`. Ethnonyms are often lemmatised in
  the plural on Wikidata (Βαστάρναι).

## Linkset

`ttl/Wikidata_LiGre.ttl` links every linked lexeme to its LiGre lemma with `ontolex:canonicalForm`, as LiLa links the
entries of lexical resources to its lemmas and as IGVLL–LiGre links IGVLL's Greek words:

```turtle
<http://www.wikidata.org/entity/L1010881> ontolex:canonicalForm <https://w3id.org/ligre/data/id/lemma/23952> .
```

The file starts with the description of the linkset
(<https://w3id.org/ligre/data/linksets/Wikidata/id/linkset>), which `ttl/Wikidata_LiGre_description.ttl` also holds
on its own: a `void:Linkset` from Wikidata (`void:subjectsTarget`) to the LiGre Lemma Bank (`void:objectsTarget`)
with `ontolex:canonicalForm` (`void:linkPredicate`), its number of links and of distinct lexemes and lemmas, and its
Dublin Core and DCAT metadata: title, creator, publisher, licence, version, and the download URL of
`ttl/Wikidata_LiGre.ttl` in the release. It is part of the LiGre Knowledge Base. The metadata is set in
`wikidata_to_ligre/settings.py` (`LINKSET_*`).

## Links on Wikidata

Wikidata has a property for LiGre lemma ids, [LiGre lemma ID](https://www.wikidata.org/wiki/Property:P15058)
(`P15058`), like `P11033` (LiLa Linking Latin URI) for Latin. `quickstatements/ligre_lemma_ids.tsv` holds one command
for every link of the linkset, to add the ids to the lexemes with
[QuickStatements](https://quickstatements.toolforge.org/):

```
L1010881	P15058	"23952"
```

The file is made from the snapshot in `data/`. Before an import, run the pipeline with `--refresh`, so that the
commands match the current lexemes.

## Review file

`review/unmatched.tsv` lists the lexemes that are not linked, in this order:

| `matches` | Meaning |
|---|---|
| `shared` | the lexeme matches one LiGre lemma, but another lexeme matches the same LiGre lemma (often a duplicate lexeme on Wikidata) |
| `several` | the lexeme matches several LiGre lemmas of its part of speech (homographs in LiGre) |
| `other part of speech` | the lemma matches LiGre lemmas, but only of another part of speech: an error in Wikidata or in LiGre |
| `none` | the lemma matches no LiGre lemma |

Its other columns are `lemma`, `category` (the lexical category in Wikidata), `lexeme` (the IRI of the lexeme),
`ligre_lemmas` (the matching LiGre lemmas: written representation, part of speech and id) and `lsj_wiki_id`.

### Manual review of samples

Two random samples of 100, drawn with `random.Random(20261215)` (`sample` on the links of `ttl/Wikidata_LiGre.ttl`,
then on the `none` rows of `review/unmatched.tsv`, for linkset 0.1.0 and the snapshot of 2026-11-13), were reviewed
by hand on 15 December 2026:

| File | Content |
|---|---|
| `review/sample_links.tsv` | 100 links, each judged `correct` or not: same word and part of speech (Wikidata lexemes rarely have senses, so homographs with the same part of speech cannot be told apart) |
| `review/sample_unmatched.tsv` | 100 lexemes that match no LiGre lemma, each with the reason (`judgement`), the LiGre lemma it is a form of (`ligre_counterpart`) and the correction made in the lemma bank (`correction`, in `data/corrections/2026-12-15_wikidata-review.tsv`) |

All 100 links are correct; one differs in gender (ἄπιος). Of the 100 unmatched lexemes, 36 are a form of a LiGre
lemma (23 spelling variants, 10 nouns from LiGre adjectives, 3 other lemma forms of LiGre verbs), 23 are proper names
or names of peoples, 30 are missing from LiGre, and 11 are inflected forms, affixes or errors in Wikidata.

## Release

A release is tagged `vX.Y.Z` with the version in `LINKSET_VERSION` (`wikidata_to_ligre/settings.py`), so that the
download URL in the description points to the linkset of that release, and its changes are listed in
`CHANGELOG.md`. LiGre includes a release once its two files are copied into `ttl/linksets/` of the
[lemma bank](https://github.com/ligre-lod/ligre_lemmabank) and the lemma bank has a new release (see its `RELEASING.md`).

Releases are archived on [Zenodo](https://doi.org/10.5281/zenodo.25095566) through the GitHub integration, with the metadata in `.zenodo.json`; the citation
metadata is in `CITATION.cff`.

## Licence

The data (the linkset in `ttl/`, the snapshot in `data/` and the review table in `review/`) is dedicated to the
public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), like Wikidata, so that the links
can be added to Wikidata (see [LICENSE-DATA.md](LICENSE-DATA.md)). The code is licensed under the MIT License (see
[LICENSE](LICENSE)).

## Code

`wikidata_to_ligre/` is the pipeline (`pipeline.py`), run by `__main__.py`, with its paths, the mapping of the
lexical categories and the metadata in `settings.py`:

- `sources/` reads the inputs: `wikidata.py` the lexemes (and downloads them), `ligre.py` the LiGre lemmas by
  written representation;
- `linking/matcher.py` matches a lexeme to the LiGre lemmas;
- `output/` writes the results: `linkset.py` the Turtle linkset, `description.py` its description, `review.py` the
  review file, `quickstatements.py` the commands for QuickStatements;
- `rdf.py` holds the namespaces and the helpers for IRIs and text shared by these modules.
