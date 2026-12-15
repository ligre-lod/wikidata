import argparse
from pathlib import Path

from . import settings
from .pipeline import PipelineOptions, run_pipeline


def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="python -m wikidata_to_ligre",
        description="Link the Ancient Greek lexemes of Wikidata to the LiGre lemma bank and list those that do not "
                    "match.",
    )
    parser.add_argument("--ligre", type=Path, default=settings.DEFAULT_LIGRE_TURTLE, help="the LiGre lemma bank dump")
    parser.add_argument("--data-dir", type=Path, default=settings.DEFAULT_DATA_DIRECTORY,
                        help="holds the snapshot of the Wikidata lexemes")
    parser.add_argument("--review-dir", type=Path, default=settings.DEFAULT_REVIEW_DIRECTORY,
                        help="where the review file is written")
    parser.add_argument("--output-dir", type=Path, default=settings.DEFAULT_OUTPUT_DIRECTORY,
                        help="where the linkset is written")
    parser.add_argument("--quickstatements-dir", type=Path, default=settings.DEFAULT_QUICKSTATEMENTS_DIRECTORY,
                        help="where the commands for QuickStatements are written")
    parser.add_argument("--refresh", action="store_true",
                        help="download the lexemes from Wikidata again instead of using the snapshot")
    parser.add_argument("--refresh-properties", action="store_true",
                        help="download the gender and Strong's numbers of the lexemes again instead of using the snapshot")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    run_pipeline(PipelineOptions(
        ligre_turtle=arguments.ligre,
        data_directory=arguments.data_dir,
        review_directory=arguments.review_dir,
        output_directory=arguments.output_dir,
        quickstatements_directory=arguments.quickstatements_dir,
        refresh=arguments.refresh,
        refresh_properties=arguments.refresh_properties,
    ))


if __name__ == "__main__":
    main()
