from collections import defaultdict
from dataclasses import dataclass

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS

from .. import settings
from ..rdf import DCAT_VERSION, LILA, ONTOLEX, local_name, text_key


@dataclass(frozen=True)
class LigreLemma:
    iri: str
    written_form: str
    pos: str
    gender: str = ""
    label: str = ""

    @property
    def lemma_id(self):
        return local_name(self.iri)

    def describe(self):
        return f"{self.written_form} {self.pos} {self.lemma_id}"


def by_id(lemma):
    return int(lemma.lemma_id) if lemma.lemma_id.isdigit() else lemma.lemma_id


class LemmaBank:
    def __init__(self, lemmas_by_written_form, version=None):
        self.lemmas_by_written_form = lemmas_by_written_form
        self.version = version

    @classmethod
    def from_turtle(cls, path):
        graph = Graph().parse(path, format="turtle")
        lemmas_by_written_form = defaultdict(set)
        for lemma in graph.subjects(RDF.type, LILA.Lemma):
            if (lemma, OWL.deprecated, Literal(True)) in graph:
                continue
            pos = "/".join(sorted(local_name(pos) for pos in graph.objects(lemma, LILA.hasPOS))) or "?"
            gender = "/".join(sorted(local_name(gender) for gender in graph.objects(lemma, LILA.hasGender)))
            label = text_key(graph.value(lemma, RDFS.label) or "")
            for written_form in map(text_key, graph.objects(lemma, ONTOLEX.writtenRep)):
                lemmas_by_written_form[written_form].add(LigreLemma(str(lemma), written_form, pos, gender, label))
        version = graph.value(URIRef(settings.LIGRE_LEMMA_BANK_IRI), DCAT_VERSION)
        return cls(dict(lemmas_by_written_form), str(version) if version else None)

    def lemmas(self, written_form):
        return sorted(self.lemmas_by_written_form.get(written_form, ()), key=by_id)
