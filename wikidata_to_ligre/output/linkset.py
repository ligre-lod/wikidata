from .. import settings
from ..linking.matcher import ONE
from .description import describe_linkset


def linkset_links(matches):
    return [(m.lexeme.iri, m.lemma.iri) for m in sorted(matches, key=lambda m: m.lexeme.number) if m.status == ONE]


def write_linkset(directory, links, retrieved, ligre_version=None):
    directory.mkdir(parents=True, exist_ok=True)
    description = describe_linkset(links, retrieved, ligre_version).serialize(format="turtle").rstrip("\n") + "\n"
    lines = [f"<{lexeme}> ontolex:canonicalForm <{lemma}> ." for lexeme, lemma in links]
    (directory / settings.LINKSET_FILENAME).write_text(description + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
    (directory / settings.DESCRIPTION_FILENAME).write_text(description, encoding="utf-8")
