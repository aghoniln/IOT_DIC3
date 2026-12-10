"""Deterministic calculations; never take nutritional density from the LLM."""
import math

def energy(grams, kcal100, fraction=1):
    if not all(math.isfinite(x) and x >= 0 for x in (grams,kcal100,fraction)) or fraction > 1:
        raise ValueError('Invalid nutrition inputs')
    return grams*kcal100*fraction/100

def estimate(low, point, high, density):
    if not 0 <= low <= point <= high:
        raise ValueError('Invalid portion interval')
    return tuple(energy(x,density) for x in (low,point,high))

def confidence(match, portion, source):
    if not all(0 <= x <= 1 for x in (match,portion,source)):
        raise ValueError('Invalid score')
    return .45*match+.40*portion+.15*source
