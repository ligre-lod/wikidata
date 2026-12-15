import csv
from collections import Counter
from urllib.parse import quote


DISAGREEMENT_COLUMNS = ["lemma", "lexeme", "ligre_id", "ligre_gender", "wikidata_gender", "lsj_link"]
AGREE = "agree"
DISAGREE = "disagree"


def compare_genders(links, properties):
    counts = Counter()
    disagreements = []
    for match in links:
        lemma = match.lemma
        if lemma.pos != "noun":
            continue
        genders = properties.get(match.lexeme.lexeme_id)
        wikidata_genders = genders.genders if genders else ()
        if not lemma.gender or "/" in lemma.gender or len(wikidata_genders) != 1:
            counts["not comparable"] += 1
            continue
        if wikidata_genders[0] == lemma.gender:
            counts[AGREE] += 1
        else:
            counts[DISAGREE] += 1
            disagreements.append(match)
    return counts, sorted(disagreements, key=lambda m: (m.lemma.written_form, m.lexeme.number))


def strongs_lemmas(links, properties):
    return {m.lemma.iri for m in links
            if properties.get(m.lexeme.lexeme_id) and properties[m.lexeme.lexeme_id].strongs}


def write_disagreements(path, disagreements, properties):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(DISAGREEMENT_COLUMNS)
        for m in disagreements:
            writer.writerow([m.lemma.written_form, m.lexeme.lexeme_id, m.lemma.lemma_id, m.lemma.gender,
                             " ".join(properties[m.lexeme.lexeme_id].genders),
                             "https://logeion.uchicago.edu/" + quote(m.lemma.written_form)])
