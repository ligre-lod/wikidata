import csv
import datetime
import io
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from dataclasses import dataclass

from .. import settings
from ..rdf import local_name, text_key

LEXEME_QUERY = f"""
SELECT ?lexeme ?lemma ?category ?lsj WHERE {{
  ?lexeme dct:language wd:{settings.ANCIENT_GREEK_ITEM} ;
          wikibase:lemma ?lemma ;
          wikibase:lexicalCategory ?category .
  FILTER(LANG(?lemma) = "grc")
  OPTIONAL {{ ?lexeme wdt:P11750 ?lsj }}
}}
"""
COLUMNS = ["lexeme", "lemma", "category", "lsj_wiki_id"]


@dataclass(frozen=True)
class Lexeme:
    iri: str
    lemmas: tuple
    category: str
    lsj_wiki_ids: tuple

    @property
    def lexeme_id(self):
        return local_name(self.iri)

    @property
    def number(self):
        return int(self.lexeme_id.removeprefix("L"))

    @property
    def category_label(self):
        return settings.CATEGORY_POS.get(self.category, (self.category, None))[0]

    @property
    def ligre_pos(self):
        return settings.CATEGORY_POS.get(self.category, (None, None))[1]


def download(path):
    url = settings.WIKIDATA_SPARQL_URL + "?" + urllib.parse.urlencode({"query": LEXEME_QUERY})
    request = urllib.request.Request(url, headers={"Accept": "text/csv", "User-Agent": settings.WIKIDATA_USER_AGENT})
    print(f"downloading the Ancient Greek lexemes of Wikidata to {path}", file=sys.stderr)
    with urllib.request.urlopen(request, timeout=300) as response:
        rows = list(csv.DictReader(io.StringIO(response.read().decode("utf-8"))))
    lexemes = defaultdict(lambda: {"lemmas": set(), "category": "", "lsj": set()})
    for row in rows:
        lexeme = lexemes[local_name(row["lexeme"])]
        lexeme["lemmas"].add(text_key(row["lemma"]))
        lexeme["category"] = local_name(row["category"])
        if row["lsj"]:
            lexeme["lsj"].add(row["lsj"])
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(COLUMNS)
        for lexeme_id in sorted(lexemes, key=lambda key: int(key.removeprefix("L"))):
            lexeme = lexemes[lexeme_id]
            writer.writerow([lexeme_id, " | ".join(sorted(lexeme["lemmas"])), lexeme["category"],
                             " ".join(sorted(lexeme["lsj"]))])
    path.with_name(settings.RETRIEVED_FILENAME).write_text(datetime.date.today().isoformat() + "\n", encoding="utf-8")


def read_lexemes(path, refresh=False):
    if refresh or not path.exists():
        download(path)
    with path.open(encoding="utf-8") as source:
        return [Lexeme(settings.WIKIDATA_ENTITY + row["lexeme"], tuple(row["lemma"].split(" | ")), row["category"],
                       tuple(row["lsj_wiki_id"].split()))
                for row in csv.DictReader(source, delimiter="\t")]


def read_retrieval_date(path):
    date_file = path.with_name(settings.RETRIEVED_FILENAME)
    return date_file.read_text(encoding="utf-8").strip() if date_file.exists() else None
