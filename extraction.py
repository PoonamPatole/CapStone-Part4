import json
import pandas as pd
import ollama
from pydantic import ValidationError

from schema import MatchInsight

# Load dataset
df = pd.read_csv("matches_cleaned.csv")

# Select first 15 records
records = df.head(15)

# Create a LIst to Store 15 records......
validated_results = []
# Process each record
for _, row in records.iterrows():
    match_text = f"""
    
    Season: {row['season']}
    City: {row['city']}
    Venue: {row['venue']}
    Team 1: {row['team1']}
    Team 2: {row['team2']}
    Toss Winner: {row['toss_winner']}
    Toss Decision: {row['toss_decision']}
    Winner: {row['winner']}
    Player of Match: {row['player_of_match']}
    Target Runs: {row['target_runs']}
    Target Overs: {row['target_overs']}
    Result Margin: {row['result_margin']}
    """
prompt = f"""
You are an IPL cricket analyst.

Read the IPL match information below.

Extract the following fields:

1. match_summary
2. winning_team
3. match_type (League, Playoff, Qualifier, Eliminator, Final)
4. performance (Excellent, Good, Average, Poor)

IMPORTANT:
Return ONLY a valid JSON object.
Do NOT include explanations.
Do NOT use markdown.
Do NOT use ```json.

Match Information:

{match_text}
"""
# Call Ollama.................
response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
# Get the Response Text..............
output = response["message"]["content"]
print("========== LLM OUTPUT ==========")
print(output)
print("================================")
# Convert JSON and Validate.............
try:
        data = json.loads(output)

        validated = MatchInsight(**data)

        validated_results.append(validated.model_dump())

except (ValidationError, json.JSONDecodeError) as e:
        print("Validation Failed")
        print(e)
data = json.loads(output)
validated = MatchInsight(**data)
validated_results.append(validated.model_dump())
with open("results.json", "w") as file:
    json.dump(validated_results, file, indent=4)

print("Structured extraction completed successfully!")
# MAl formed output test...................
print("\nTesting malformed output...\n")
bad_output = {
    "match_summary": "Mumbai won the match.",
    "winning_team": "Mumbai Indians",
    "match_type": "league",      # Wrong case
    "performance": "Amazing"     # Invalid value
}
try:
    MatchInsight(**bad_output)
    print("Malformed output passed validation (Unexpected)")

except ValidationError as e:
    print("Validation Error Detected!")
    print(e)