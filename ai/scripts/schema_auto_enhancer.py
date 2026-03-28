import os
import re
import json

# =========================
# PATHS
# =========================

input_file = "ai/data/processed/schema/schema1/text/schema.txt"
output_file = "ai/data/processed/schema/schema_auto.json"


# =========================
# CLEAN TEXT
# =========================

def clean_text(text):
    text = text.lower()

    # remove unwanted noise
    remove_words = [
        "vce", "co1", "co2", "co3", "l1", "l2", "l3", "l4",
        "marks", "page", "date", "time", "subject"
    ]

    for word in remove_words:
        text = text.replace(word, "")

    text = re.sub(r'\s+', ' ', text)

    return text


# =========================
# KEYWORD EXTRACTOR
# =========================

def extract_keywords(text, candidates):
    return [word for word in candidates if word in text]


# =========================
# SCHEMA ENHANCER
# =========================

def enhance_schema(text):

    schema = {}

    # ---------- PART A ----------

    if "personal assistant" in text:
        schema["1a"] = {
            "keywords": ["siri", "alexa", "google assistant"],
            "marks": 1,
            "partial": 0.5
        }

    if "mouse" in text and "mice" in text:
        schema["1b"] = {
            "keywords": ["morphology", "irregular plural"],
            "marks": 1
        }

    if "lemma" in text:
        schema["1c"] = {
            "keywords": ["lemma", "base form", "root"],
            "marks": 1
        }

    if "international" in text:
        schema["1d"] = {
            "keywords": ["inter", "nation", "al"],
            "marks": 1
        }

    if "syntax" in text and "semantic" in text:
        schema["1e"] = {
            "keywords": ["syntax", "structure", "semantic", "meaning"],
            "marks": 1
        }

    if "dependency" in text or "constituency" in text:
        schema["1f"] = {
            "keywords": ["dependency", "constituency"],
            "marks": 1,
            "partial": 0.5
        }

    if "shift" in text and "reduce" in text:
        schema["1g"] = {
            "keywords": ["shift reduce"],
            "marks": 1
        }

    if "cyk" in text:
        schema["1h"] = {
            "keywords": ["cyk", "grammar"],
            "marks": 1
        }

    if "jaccard" in text and "0.8" in text:
        schema["1i"] = {
            "keywords": ["jaccard", "0.8"],
            "marks": 1
        }

    if "edit distance" in text:
        schema["1j"] = {
            "keywords": ["insertion", "deletion", "substitution"],
            "marks": 1
        }

    # ---------- PART B ----------

    schema["2"] = {
        "keywords": ["accuracy", "precision", "recall", "f1", "mse"],
        "marks": 5
    }

    schema["3"] = {
        "keywords": ["unification", "feature", "morphology"],
        "marks": 5
    }

    schema["4"] = {
        "keywords": ["topic", "tf-idf", "similarity", "clustering"],
        "marks": 5
    }

    schema["5"] = {
        "keywords": ["shift", "reduce", "stack", "parsing"],
        "marks": 5
    }

    schema["6"] = {
        "keywords": ["cyk", "grammar", "table"],
        "marks": 5
    }

    schema["7"] = {
        "keywords": ["jaccard", "edit distance", "operations"],
        "marks": 5
    }

    return schema


# =========================
# MAIN
# =========================

if not os.path.exists(input_file):
    print("❌ Schema file not found:", input_file)
    exit()

with open(input_file, "r", encoding="utf-8") as f:
    raw_text = f.read()

cleaned = clean_text(raw_text)

schema = enhance_schema(cleaned)

# save JSON
os.makedirs(os.path.dirname(output_file), exist_ok=True)

with open(output_file, "w") as f:
    json.dump(schema, f, indent=4)

print("✅ AUTO SCHEMA GENERATED")
print("📁 Saved at:", output_file)