from pathlib import Path

REPOSITORY_DIRECTORY = Path(__file__).resolve().parent.parent
LIGRE_LOD_DIRECTORY = REPOSITORY_DIRECTORY.parent

DEFAULT_LIGRE_TURTLE = LIGRE_LOD_DIRECTORY / "ligre_lemmabank" / "ttl" / "ligre_lemmabank.ttl"

DEFAULT_DATA_DIRECTORY = REPOSITORY_DIRECTORY / "data"
DEFAULT_REVIEW_DIRECTORY = REPOSITORY_DIRECTORY / "review"
DEFAULT_OUTPUT_DIRECTORY = REPOSITORY_DIRECTORY / "ttl"
DEFAULT_QUICKSTATEMENTS_DIRECTORY = REPOSITORY_DIRECTORY / "quickstatements"

WIKIDATA_SPARQL_URL = "https://query.wikidata.org/sparql"
WIKIDATA_USER_AGENT = "wikidata-to-ligre/0.1 (https://github.com/ligre-lod/wikidata)"
WIKIDATA_ENTITY = "http://www.wikidata.org/entity/"
ANCIENT_GREEK_ITEM = "Q35497"
LEXEMES_FILENAME = "wikidata_grc_lexemes.tsv"
RETRIEVED_FILENAME = "wikidata_grc_lexemes.retrieved"

CATEGORY_POS = {
    "Q1084": ("noun", "noun"),
    "Q66364639": ("indeclinable noun", "noun"),
    "Q147276": ("proper noun", "proper_noun"),
    "Q34698": ("adjective", "adjective"),
    "Q24905": ("verb", "verb"),
    "Q380057": ("adverb", "adverb"),
    "Q4833830": ("preposition", "adposition"),
    "Q28833099": ("coordinating conjunction", "coordinating_conjunction"),
    "Q134830": ("prefix", None),
    "Q102047": ("suffix", None),
}

PROPERTIES_FILENAME = "wikidata_grc_properties.tsv"
PROPERTIES_RETRIEVED_FILENAME = "wikidata_grc_properties.retrieved"
GENDER_PROPERTY = "P5185"
STRONGS_PROPERTY = "P11416"
GENDER_ITEMS = {"Q499327": "masculine", "Q1775415": "feminine", "Q1775461": "neuter"}

UNMATCHED_FILENAME = "unmatched.tsv"
GENDER_DISAGREEMENTS_FILENAME = "gender_disagreements.tsv"
LINKSET_FILENAME = "Wikidata_LiGre.ttl"
DESCRIPTION_FILENAME = "Wikidata_LiGre_description.ttl"
QUICKSTATEMENTS_FILENAME = "ligre_lemma_ids.tsv"
LIGRE_LEMMA_PROPERTY = "P15058"

LINKSET_VERSION = "0.2.0"
LINKSET_IRI = "https://w3id.org/ligre/data/linksets/Wikidata/id/linkset"
LINKSET_DISTRIBUTION_IRI = "https://w3id.org/ligre/data/linksets/Wikidata/id/distribution"
LINKSET_TITLE = "Wikidata–LiGre linkset"
LINKSET_DESCRIPTION = (
    "Links from the Ancient Greek lexemes of Wikidata to their lemmas in the LiGre Lemma Bank for Ancient Greek: "
    "one link for every lexeme whose lemma and lexical category match exactly one LiGre lemma, and whose LiGre "
    "lemma matches no other lexeme or, if it does, whose lemma is the only one that is the label of that LiGre lemma."
)
LINKSET_REPOSITORY_URL = "https://github.com/ligre-lod/wikidata"
LINKSET_DOWNLOAD_URL = (
    LINKSET_REPOSITORY_URL.replace("github.com", "raw.githubusercontent.com")
    + f"/v{LINKSET_VERSION}/ttl/{LINKSET_FILENAME}"
)
LINKSET_CREATORS = (
    {"name": "Paulien Lemay", "iri": "https://orcid.org/0009-0004-2388-9233"},
)
LINKSET_PUBLISHER = {"name": "Ghent University", "iri": "https://ror.org/00cv9y106"}
LINKSET_LICENSE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
LINKSET_LICENSE_TITLE = "Creative Commons CC0 1.0 Universal"
KNOWLEDGE_BASE_IRI = "https://w3id.org/ligre/data/id/KnowledgeBase"
KNOWLEDGE_BASE_HOMEPAGE = "https://ligre-lod.github.io/"
LIGRE_LEMMA_BANK_IRI = "https://w3id.org/ligre/data/id/lemma/LemmaBank"
WIKIDATA_DATASET_IRI = "http://www.wikidata.org/entity/Q2013"
WIKIDATA_URL = "https://www.wikidata.org/"
