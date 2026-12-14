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

It prints how many lexemes it checked, how many it linked, and why the others are not linked.

| Option | Default |
|---|---|
| `--ligre` | the lemma bank dump in `../ligre_lemmabank/ttl/ligre_lemmabank.ttl` |
| `--data-dir` | `data/`, which holds the snapshot of the Wikidata lexemes |
| `--review-dir` | `review/` |
| `--output-dir` | `ttl/` |
| `--quickstatements-dir` | `quickstatements/` |
| `--refresh` | download the lexemes from the Wikidata Query Service again instead of using the snapshot |

## Wikidata snapshot

Wikidata changes every day, so the lexemes are read from a snapshot, which makes a run reproducible.
`data/wikidata_grc_lexemes.tsv` has one row per lexeme: its id (`L…`), its Ancient Greek lemma (`grc`, in Unicode
NFC; several are separated by ` | `), its lexical category (a Wikidata item) and its LSJ Wiki ids.
`data/wikidata_grc_lexemes.retrieved` holds the date of the download, which the description of the linkset
states. The snapshot is downloaded when it is missing or with `--refresh`.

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
links are one-to-one.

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
