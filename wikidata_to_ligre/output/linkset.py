from .. import settings
from ..linking.matcher import ONE
from .description import describe_linkset


def linkset_links(matches):
    linked = [match for match in matches if match.status == ONE]
    return [(match.lexeme.iri, match.lemma.iri) for match in sorted(linked, key=lambda match: match.lexeme.number)]


def write_linkset(directory, links, retrieval_date, ligre_version=None):
    directory.mkdir(parents=True, exist_ok=True)
    graph = describe_linkset(links, retrieval_date, ligre_version)
    description = graph.serialize(format="turtle").rstrip("\n") + "\n"
    lines = [f"<{lexeme}> ontolex:canonicalForm <{lemma}> ." for lexeme, lemma in links]
    (directory / settings.LINKSET_FILENAME).write_text(description + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
    (directory / settings.DESCRIPTION_FILENAME).write_text(description, encoding="utf-8")
