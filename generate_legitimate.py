# generate_legitimate.py
import pandas as pd

# Sizin rəsmi domainlər + sadə legitimate siyahısı (real istifadədə genişləndirin)
legitimate_domains = [
    "kapitalbank.az", "bankofbaku.az", "pashabank.az",
    "google.com", "amazon.com", "wikipedia.org"  # + daha çox əlavə edin
] * 1000  # Balans üçün təkrarlayın

df_legit = pd.DataFrame({
    "domain": legitimate_domains,
    "label": 0  # Legitimate
})

df_legit.to_csv("data/legitimate_domains.csv", index=False)
print(f"Legitimate dataset: {len(df_legit)} nümunə")