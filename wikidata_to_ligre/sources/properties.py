import csv
import datetime
import io
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from dataclasses import dataclass

from .. import settings
from ..rdf import local_name

PROPERTIES_QUERY = f"""
SELECT ?lexeme ?gender ?strongs WHERE {{
  ?lexeme dct:language wd:{settings.ANCIENT_GREEK_ITEM} .
  {{ ?lexeme wdt:{settings.GENDER_PROPERTY} ?gender }} UNION {{ ?lexeme wdt:{settings.STRONGS_PROPERTY} ?strongs }}
}}
"""
COLUMNS = ["lexeme", "gender", "strongs"]


@dataclass(frozen=True)
class LexemeProperties:
    genders: tuple
    strongs: tuple


def download(path):
    url = settings.WIKIDATA_SPARQL_URL + "?" + urllib.parse.urlencode({"query": PROPERTIES_QUERY})
    request = urllib.request.Request(url, headers={"Accept": "text/csv", "User-Agent": settings.WIKIDATA_USER_AGENT})
    print(f"downloading the gender and Strong's numbers of the Ancient Greek lexemes to {path}", file=sys.stderr)
    with urllib.request.urlopen(request, timeout=300) as response:
        rows = list(csv.DictReader(io.StringIO(response.read().decode("utf-8"))))
    lexemes = defaultdict(lambda: {"gender": set(), "strongs": set()})
    for row in rows:
        lexeme = lexemes[local_name(row["lexeme"])]
        if row["gender"]:
            lexeme["gender"].add(settings.GENDER_ITEMS.get(local_name(row["gender"]), local_name(row["gender"])))
        if row["strongs"]:
            lexeme["strongs"].add(row["strongs"])
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(COLUMNS)
        for lexeme_id in sorted(lexemes, key=lambda key: int(key.removeprefix("L"))):
            lexeme = lexemes[lexeme_id]
            writer.writerow([lexeme_id, " ".join(sorted(lexeme["gender"])), " ".join(sorted(lexeme["strongs"]))])
    path.with_name(settings.PROPERTIES_RETRIEVED_FILENAME).write_text(datetime.date.today().isoformat() + "\n",
                                                                       encoding="utf-8")


def read_properties(path, refresh=False):
    if refresh or not path.exists():
        download(path)
    with path.open(encoding="utf-8") as source:
        return {row["lexeme"]: LexemeProperties(tuple(row["gender"].split()), tuple(row["strongs"].split()))
                for row in csv.DictReader(source, delimiter="\t")}


def retrieved(path):
    marker = path.with_name(settings.PROPERTIES_RETRIEVED_FILENAME)
    return marker.read_text(encoding="utf-8").strip() if marker.exists() else None
