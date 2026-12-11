import csv

from ..linking.matcher import NONE, OTHER_POS, SEVERAL, SHARED

UNMATCHED_COLUMNS = ["matches", "lemma", "category", "lexeme", "ligre_lemmas", "lsj_wiki_id"]
UNMATCHED_ORDER = {SHARED: 0, SEVERAL: 1, OTHER_POS: 2, NONE: 3}


def unmatched_rows(matches):
    rows = [[m.status, " | ".join(m.lexeme.lemmas), m.lexeme.category_label, m.lexeme.iri,
             " ".join(lemma.describe() for lemma in m.candidates), " ".join(m.lexeme.lsj_wiki_ids)]
            for m in matches if m.status in UNMATCHED_ORDER]
    return sorted(rows, key=lambda row: (UNMATCHED_ORDER[row[0]], row[1], row[3]))


def write_unmatched(path, matches):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(UNMATCHED_COLUMNS)
        writer.writerows(unmatched_rows(matches))
