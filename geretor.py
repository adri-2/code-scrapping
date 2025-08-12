import tldextract
import random

def generate_site_names(url, num_variants=5):
    extracted = tldextract.extract(url)
    base_name = extracted.domain  # Nom principal du site
    
    suffixes = ["hub", "world", "zone", "plus", "pro", "tech", "net", "store", "site"]
    prefixes = ["my", "the", "best", "super", "top", "go"]
    
    variants = set()
    while len(variants) < num_variants:
        variant = random.choice(prefixes) + base_name + random.choice(suffixes)
        variants.add(variant)

    return list(variants)

# Exemple d'utilisation
url = "https://www.exemple.com"
generated_names = generate_site_names(url)
print(generated_names)
