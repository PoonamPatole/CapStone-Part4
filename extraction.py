import json
import ollama
import re
from schema import TicketSchema
from pydantic import ValidationError

Model = "llama3.2:latest"
# Load all records from JSON File.......................
with open("support_tickets.json", "r") as file:
    tickets = json.load(file)

results = []

def ask(prompt: str, temperature: float = 0.0, max_tokens: int = 200) -> str:
    r = ollama.generate(
        model=Model,
        prompt=prompt,
        options={"temperature": temperature, "num_predict": max_tokens},
    )
    return r.response.strip()

models = [m.model for m in ollama.list().models]
print("Ollama is running ✓ | Model:", Model)
for ticket in tickets:

    prompt = f"""
You are a customer support analyst for Meesho.

Your task is to read the customer's complaint and extract structured information.

Extract the following fields:

1. category
2. urgency
3. summary

Rules:

Category must be one of:
Wrong Product
Damaged Product
Missing Item
Refund
Payment
Delivery
Cancellation
Tracking
Address Update
Quality Issue

Urgency must be one of:
Low
Medium
High

Summary must be one short sentence.

Return ONLY valid JSON.

Customer Complaint:

{ticket["text"]}
"""

    response = ask(prompt)

    print(f"\nTicket ID: {ticket['id']}")
    print("LLM Response:")
    print(response)

    try:

        data = json.loads(response)

        validated = TicketSchema(**data)

        results.append(validated.model_dump())

        print("✓ Validation Passed")

    except json.JSONDecodeError:

        print("✗ Invalid JSON returned by LLM")

    except ValidationError as e:

        print("✗ Schema Validation Failed")
        print(e)

# Save validated results
with open("results.json", "w") as file:
    json.dump(results, file, indent=4)

print("\nAll valid records have been saved to results.json")