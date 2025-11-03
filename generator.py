# generator.py
from Levenshtein import distance
import tldextract

def generate_typos(domain):
    base = domain.split('.')[0]
    variants = set()

    # 1. Tire əlavə et
    variants.add(f"{base}-login.com")
    variants.add(f"{base}bank.com")

    # 2. TLD dəyiş
    for tld in ['com', 'net', 'org', 'co', 'io', 'az']:
        variants.add(f"{base}.{tld}")

    # 3. Homoglif (sadə)
    homoglyphs = {'a': 'а', 'e': 'е', 'o': 'о'}
    for lat, cyr in homoglyphs.items():
        variants.add(base.replace(lat, cyr) + '.com')

    # 4. Bit flipping
    for i in range(len(base)):
        variants.add(base[:i] + base[i].swapcase() + base[i+1:] + '.com')

    return [v for v in variants if v != domain]