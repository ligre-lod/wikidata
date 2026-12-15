import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from . import settings
from .linking.matcher import NONE, ONE, OTHER_POS, SEVERAL, SHARED, match_all
from .output.gender import AGREE, DISAGREE, compare_genders, strongs_lemmas, write_disagreements
from .output.linkset import linkset_links, write_linkset
from .output.quickstatements import write_quickstatements
from .output.review import write_unmatched
from .sources.ligre import LemmaBank
from .sources.properties import read_properties
from .sources.properties import retrieved as properties_retrieved
from .sources.wikidata import read_lexemes, read_retrieval_date


@dataclass(frozen=True)
class PipelineOptions:
    ligre_turtle: Path
    data_directory: Path
    review_directory: Path
    output_directory: Path
    quickstatements_directory: Path
    refresh: bool
    refresh_properties: bool = False


def report(matches, links, options, retrieval_date):
    statuses = Counter(match.status for match in matches)
    print(f"{len(matches)} Ancient Greek lexemes of Wikidata (retrieved on {retrieval_date}): {statuses[ONE]} match "
          f"one LiGre lemma with their lexical category, {statuses[SHARED]} match a LiGre lemma that another lexeme "
          f"also matches, {statuses[SEVERAL]} several, {statuses[OTHER_POS]} only lemmas of another part of speech, "
          f"{statuses[NONE]} none", file=sys.stderr)
    print(f"{len(links)} lexemes linked to their LiGre lemma in "
          f"{options.output_directory / settings.LINKSET_FILENAME}, described in "
          f"{options.output_directory / settings.DESCRIPTION_FILENAME}; the others are listed in "
          f"{options.review_directory / settings.UNMATCHED_FILENAME}", file=sys.stderr)


def report_properties(counts, strongs, options, retrieved_on):
    compared = counts[AGREE] + counts[DISAGREE]
    share = f"{100 * counts[AGREE] / compared:.1f}%" if compared else "-"
    print(f"gender and Strong's numbers of Wikidata retrieved on {retrieved_on}: of the {compared} linked nouns with a "
          f"single gender in LiGre and in Wikidata, {counts[AGREE]} agree ({share}) and {counts[DISAGREE]} disagree, "
          f"listed in {options.review_directory / settings.GENDER_DISAGREEMENTS_FILENAME}; {len(strongs)} LiGre lemmas "
          f"are linked to a lexeme with a Strong's number", file=sys.stderr)


def run_pipeline(options):
    lexemes_path = options.data_directory / settings.LEXEMES_FILENAME
    lexemes = read_lexemes(lexemes_path, options.refresh)
    retrieval_date = read_retrieval_date(lexemes_path)
    lemma_bank = LemmaBank.from_turtle(options.ligre_turtle)
    matches = match_all(lexemes, lemma_bank)
    write_unmatched(options.review_directory / settings.UNMATCHED_FILENAME, matches)
    links = linkset_links(matches)
    write_linkset(options.output_directory, links, retrieval_date, lemma_bank.version)
    write_quickstatements(options.quickstatements_directory, links)
    report(matches, links, options, retrieval_date)
    properties_path = options.data_directory / settings.PROPERTIES_FILENAME
    properties = read_properties(properties_path, options.refresh_properties)
    linked = [m for m in matches if m.status == ONE]
    counts, disagreements = compare_genders(linked, properties)
    write_disagreements(options.review_directory / settings.GENDER_DISAGREEMENTS_FILENAME, disagreements, properties)
    report_properties(counts, strongs_lemmas(linked, properties), options, properties_retrieved(properties_path))
