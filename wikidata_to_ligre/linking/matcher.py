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


def match_lexeme(lexeme, lemma_bank):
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
    matches = [match_lexeme(lexeme, lemma_bank) for lexeme in lexemes]
    lexemes_per_lemma = Counter(match.lemma.iri for match in matches if match.status == ONE)
    return [Match(match.lexeme, SHARED, (match.lemma,))
            if match.status == ONE and lexemes_per_lemma[match.lemma.iri] > 1 else match
            for match in matches]
