import os
import pandas as pd
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# ======================
# PATH
# ======================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "data", "final", "final_dataset.csv")

if not os.path.exists(DATA_FILE):
    print("❌ Dataset not found")
    exit()

# ======================
# LOAD DATA
# ======================
df = pd.read_csv(DATA_FILE)
df = df.dropna()

df["input_text"] = (
    df["Question_Text"].astype(str) + " [SEP] " +
    df["Student_Answer"].astype(str) + " [SEP] " +
    df["Keywords"].astype(str)
)

df["label"] = df["Teacher_Marks"].astype(float)
df = df[["input_text", "label"]]

print("📊 Samples:", len(df))

# ======================
# SPLIT
# ======================
train_df, val_df = train_test_split(df, test_size=0.1, random_state=42)

train_dataset = Dataset.from_pandas(train_df.reset_index(drop=True))
val_dataset = Dataset.from_pandas(val_df.reset_index(drop=True))

# ======================
# FAST MODEL
# ======================
model_name = "microsoft/deberta-v3-small"

print("⬇ Loading FAST model...")

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=1
)

# ======================
# TOKENIZE
# ======================
def tokenize(example):
    return tokenizer(
        example["input_text"],
        truncation=True,
        padding="max_length",
        max_length=128   # faster
    )

train_dataset = train_dataset.map(tokenize, batched=True)
val_dataset = val_dataset.map(tokenize, batched=True)

train_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])
val_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])

# ======================
# METRIC
# ======================
def compute_metrics(eval_pred):
    preds, labels = eval_pred
    preds = preds.flatten()
    return {"mse": mean_squared_error(labels, preds)}

# ======================
# TRAIN CONFIG (FAST)
# ======================
training_args = TrainingArguments(
    output_dir="./results_fast",
    learning_rate=3e-5,
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    num_train_epochs=1,   # faster
    logging_steps=5,
    report_to="none"
)

# ======================
# TRAIN
# ======================
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    compute_metrics=compute_metrics
)

print("🚀 FAST TRAINING STARTED...")
trainer.train()

# ======================
# SAVE
# ======================
MODEL_PATH = os.path.join(BASE_DIR, "models", "deberta_fast")
os.makedirs(MODEL_PATH, exist_ok=True)

trainer.save_model(MODEL_PATH)

print("\n🔥 FAST MODEL TRAINED SUCCESSFULLY")
print("📁 Saved at:", MODEL_PATH)