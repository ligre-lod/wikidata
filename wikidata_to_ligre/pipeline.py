import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from . import settings
from .linking.matcher import NONE, ONE, OTHER_POS, SEVERAL, SHARED, match_all
from .output.linkset import linkset_links, write_linkset
from .output.quickstatements import write_quickstatements
from .output.review import write_unmatched
from .sources.ligre import LemmaBank
from .sources.wikidata import read_lexemes, retrieved


@dataclass(frozen=True)
class PipelineOptions:
    ligre_turtle: Path
    data_directory: Path
    review_directory: Path
    output_directory: Path
    quickstatements_directory: Path
    refresh: bool


def report(matches, links, options, retrieved_on):
    statuses = Counter(m.status for m in matches)
    print(f"{len(matches)} Ancient Greek lexemes of Wikidata (retrieved on {retrieved_on}): {statuses[ONE]} match one "
          f"LiGre lemma with their lexical category, {statuses[SHARED]} match a LiGre lemma that another lexeme also "
          f"matches, {statuses[SEVERAL]} several, {statuses[OTHER_POS]} only lemmas of another part of speech, "
          f"{statuses[NONE]} none", file=sys.stderr)
    print(f"{len(links)} lexemes linked to their LiGre lemma in {options.output_directory / settings.LINKSET_FILENAME}, "
          f"described in {options.output_directory / settings.DESCRIPTION_FILENAME}; the others are listed in "
          f"{options.review_directory / settings.UNMATCHED_FILENAME}", file=sys.stderr)


def run_pipeline(options):
    lexemes_path = options.data_directory / settings.LEXEMES_FILENAME
    lexemes = read_lexemes(lexemes_path, options.refresh)
    retrieved_on = retrieved(lexemes_path)
    lemma_bank = LemmaBank.from_turtle(options.ligre_turtle)
    matches = match_all(lexemes, lemma_bank)
    write_unmatched(options.review_directory / settings.UNMATCHED_FILENAME, matches)
    links = linkset_links(matches)
    write_linkset(options.output_directory, links, retrieved_on, lemma_bank.version)
    write_quickstatements(options.quickstatements_directory, links)
    report(matches, links, options, retrieved_on)
