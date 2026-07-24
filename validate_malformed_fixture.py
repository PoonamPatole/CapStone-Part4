import json

from schema import TicketSchema
from pydantic import ValidationError

with open("malformed_fixture.json","r") as file:

    bad_data = json.load(file)

print("Malformed Response")
print(bad_data)

print()

try:

    validated = TicketSchema(**bad_data)

    print("Validation Passed")

except ValidationError as e:

    print("Validation Failed")

    print(e)