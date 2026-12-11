from collections import Counter
from dataclasses import dataclass

ONE = "one"
SHARED = "shared"
SEVERAL = "several"
OTHER_POS = "other part of speech"
NONE = "none"


@dataclass(frozen=True)
class Match:
    lexeme: object
    status: str
    candidates: tuple
    lemma: object = None


def has_pos(lemma, pos):
    return pos is not None and pos in lemma.pos.split("/")


def match(lexeme, lemma_bank):
    candidates = tuple(sorted({lemma for form in lexeme.lemmas for lemma in lemma_bank.lemmas(form)},
                              key=lambda lemma: lemma.iri))
    same_pos = [lemma for lemma in candidates if has_pos(lemma, lexeme.ligre_pos)]
    if len(same_pos) == 1:
        return Match(lexeme, ONE, candidates, same_pos[0])
    if len(same_pos) > 1:
        return Match(lexeme, SEVERAL, tuple(same_pos))
    if candidates:
        return Match(lexeme, OTHER_POS, candidates)
    return Match(lexeme, NONE, candidates)


def match_all(lexemes, lemma_bank):
    matches = [match(lexeme, lemma_bank) for lexeme in lexemes]
    targets = Counter(m.lemma.iri for m in matches if m.status == ONE)
    return [Match(m.lexeme, SHARED, (m.lemma,)) if m.status == ONE and targets[m.lemma.iri] > 1 else m
            for m in matches]
