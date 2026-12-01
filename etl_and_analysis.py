import pandas as pd

def standardize_tag(raw_tag):
    cleaned = str(raw_tag).strip().lower().replace("-", "_").replace(" ", "_")
    if any(k in cleaned for k in ["sr", "senior"]):
        level = "Senior"
    elif any(k in cleaned for k in ["mid", "medium"]):
        level = "Mid"
    else:
        level = "Junior"
    topic = " ".join(cleaned.split("_")[:2]).upper()
    return pd.Series([topic, level])

# 1. Clean & standardize 500+ raw question-bank records
qbank_df = pd.read_csv("raw_question_bank.csv")
qbank_df[["Clean_Topic", "Role_Level"]] = qbank_df["raw_tag"].apply(standardize_tag)
qbank_df["question_prompt"] = qbank_df["question_prompt"].str.strip()
qbank_df = qbank_df.drop_duplicates(subset=["question_id"])
qbank_df.to_csv("cleaned_question_bank.csv", index=False)

# 2. Clean & standardize raw learner engagement logs
df = pd.read_csv("raw_learner_engagement.csv")
df[["Clean_Topic", "Role_Level"]] = df["raw_topic_tag"].apply(standardize_tag)
df["Completion_Rate_Pct"] = round((df["lessons_completed"] / df["lessons_total"]) * 100.0, 1)
df["Dropped_Off"] = df["Completion_Rate_Pct"] < 50.0

output_cols = [
    "user_id", "track", "module_name", "lessons_total", "lessons_completed",
    "time_spent_mins", "quiz_score", "Clean_Topic", "Role_Level",
    "Completion_Rate_Pct", "Dropped_Off"
]
df[output_cols].to_csv("cleaned_learner_engagement.csv", index=False)

# 3. Generate track-level funnel & retention summary
track_summary = df.groupby("track").agg(
    Learners=("user_id", "count"),
    Avg_Completion_Pct=("Completion_Rate_Pct", "mean"),
    Drop_Off_Rate_Pct=("Dropped_Off", lambda x: round(x.mean() * 100.0, 1)),
    Avg_Quiz_Score=("quiz_score", "mean")
).round(1).reset_index().sort_values("Drop_Off_Rate_Pct", ascending=False)

print(f"Standardized {len(qbank_df)} question-bank records and {len(df)} learner logs.\n")
print("=== TRACK-LEVEL ENGAGEMENT SUMMARY ===")
print(track_summary.to_string(index=False))
