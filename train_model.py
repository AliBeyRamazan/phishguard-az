# train_model.py
import pandas as pd
import pickle
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from xgboost import XGBClassifier
from Levenshtein import distance
import tldextract
import re
import yaml

# --- Konfiqurasiya ---
def load_config():
    with open("config.yaml", "r") as f:
        return yaml.safe_load(f)

config = load_config()
official_domains = config["official_domains"]

# --- Feature Çıxarma (ml_model.py ilə eyni) ---
def extract_features(domain, official_list):
    ext = tldextract.extract(domain)
    features = {}

    features['length'] = len(domain)
    features['digits'] = sum(c.isdigit() for c in domain)
    features['hyphens'] = domain.count('-')
    features['dots'] = domain.count('.')
    features['entropy'] = len(set(domain)) / len(domain) if domain else 0

    # Levenshtein məsafəsi (rəsmi domainlərə)
    min_dist = min(distance(domain, off) for off in official_list) if official_list else 100
    features['min_lev'] = min_dist

    # TLD
    features['tld_com'] = 1 if ext.suffix == 'com' else 0
    features['tld_net'] = 1 if ext.suffix == 'net' else 0
    features['tld_org'] = 1 if ext.suffix == 'org' else 0

    # Şübhəli sözlər
    suspicious = ['login', 'secure', 'bank', 'update', 'verify', 'account', 'password']
    features['suspicious_word'] = any(word in domain for word in suspicious)

    # Subdomain sayı
    features['subdomain_count'] = len(ext.subdomain.split('.')) if ext.subdomain else 0

    return list(features.values())

# --- Dataset Yüklə ---
try:
    phish_df = pd.read_csv("data/phishtank_phishing.csv")
    legit_df = pd.read_csv("data/legitimate_domains.csv")
except FileNotFoundError as e:
    print(f"Xəta: {e}")
    print("Əvvəlcə `download_phishtank.py` və `generate_legitimate.py` işə salın!")
    exit(1)

print(f"Phishing: {len(phish_df)} | Legitimate: {len(legit_df)}")

# --- Balanslaşdır (phishing daha çox ola bilər) ---
min_size = min(len(phish_df), len(legit_df))
phish_df = phish_df.sample(min_size, random_state=42)
legit_df = legit_df.sample(min_size, random_state=42)

df = pd.concat([phish_df, legit_df], ignore_index=True)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)  # Shuffle

# --- Features ---
X = np.array([extract_features(dom, official_domains) for dom in df["domain"]])
y = df["label"].values

# --- Train/Test ---
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# --- Model ---
print("Model təlim olunur (XGBoost)...")
clf = XGBClassifier(
    n_estimators=300,
    max_depth=8,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric='logloss'
)
clf.fit(X_train, y_train)

# --- Qiymətləndirmə ---
y_pred = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nDəqiqlik: {accuracy:.2%}")
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=["Legitimate", "Phishing"]))

# --- Saxla ---
model_path = "models/phishing_model.pkl"
with open(model_path, "wb") as f:
    pickle.dump((clf, None, official_domains), f)

print(f"\nModel saxlanıldı: {model_path}")
print("İndi `main.py` işə salın!")