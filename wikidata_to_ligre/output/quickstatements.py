from .. import settings


def identifier(lemma_iri):
    return lemma_iri.rsplit("/", 1)[-1]


def lexeme_id(lexeme_iri):
    return lexeme_iri.rsplit("/", 1)[-1]


def write_quickstatements(directory, links):
    directory.mkdir(parents=True, exist_ok=True)
    lines = [f'{lexeme_id(lexeme)}\t{settings.LIGRE_LEMMA_PROPERTY}\t"{identifier(lemma)}"' for lexeme, lemma in links]
    (directory / settings.QUICKSTATEMENTS_FILENAME).write_text("\n".join(lines) + "\n", encoding="utf-8")
