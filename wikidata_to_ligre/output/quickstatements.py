from .. import settings
from ..rdf import local_name


def write_quickstatements(directory, links):
    directory.mkdir(parents=True, exist_ok=True)
    lines = [f'{local_name(lexeme)}\t{settings.LIGRE_LEMMA_PROPERTY}\t"{local_name(lemma)}"' for lexeme, lemma in links]
    (directory / settings.QUICKSTATEMENTS_FILENAME).write_text("\n".join(lines) + "\n", encoding="utf-8")
