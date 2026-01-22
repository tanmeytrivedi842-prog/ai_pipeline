import random

# Step 1 — Data Ingestion
def load_user_data():
    return {
        "age": 25,
        "income": 45000,
        "credit_score": 720
    }

# Step 2 — Preprocessing
def preprocess(data):
    data["income"] = data["income"] / 1000  # normalize
    return data

# Step 3 — Rule Engine
def rule_engine(data):
    if data["credit_score"] > 700:
        return "LOW_RISK"
    return "HIGH_RISK"

# Step 4 — AI Model (mock logic)
def model_predict(data):
    score = random.uniform(0, 1)
    return score

# Step 5 — Decision Logic
def make_decision(rule, score):
    if rule == "LOW_RISK" and score > 0.5:
        return "APPROVE_LOAN"
    return "REJECT_LOAN"

# Step 6 — Logging
def log_decision(result):
    print("Decision Logged:", result)

# Step 7 — Final Response
def run_pipeline():
    data = load_user_data()
    data = preprocess(data)
    rule = rule_engine(data)
    score = model_predict(data)
    decision = make_decision(rule, score)
    log_decision(decision)
    return decision


if __name__ == "__main__":
    print("Final Result:", run_pipeline())
