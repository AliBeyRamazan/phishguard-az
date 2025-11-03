# ml_model.py
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from Levenshtein import distance
import tldextract
import re

# Sadə model (əvvəlcədən təlim olunmuş)
MODEL_PATH = "models/phishing_model.pkl"

try:
    with open(MODEL_PATH, 'rb') as f:
        clf, vectorizer, official_domains = pickle.load(f)
except:
    print("Model tapılmadı. Təlim skriptini işə salın.")
    clf, vectorizer, official_domains = None, None, []

def extract_features(domain, official_list):
    ext = tldextract.extract(domain)
    features = {}

    features['length'] = len(domain)
    features['digits'] = sum(c.isdigit() for c in domain)
    features['hyphens'] = domain.count('-')
    features['dots'] = domain.count('.')
    features['entropy'] = len(set(domain)) / len(domain) if domain else 0

    # Levenshtein məsafəsi
    min_dist = min(distance(domain, off) for off in official_list) if official_list else 100
    features['min_lev'] = min_dist

    # TLD populyarlığı
    features['tld_com'] = 1 if ext.suffix == 'com' else 0

    # Sadə regex: login, secure, bank
    features['suspicious_word'] = any(w in domain for w in ['login', 'secure', 'bank', 'update'])

    return list(features.values())

def predict_phishing(domain, threshold=0.85):
    if not clf: return 0.0
    X = [extract_features(domain, official_domains)]
    prob = clf.predict_proba(np.array(X))[0][1]
    return prob if prob > threshold else 0.0