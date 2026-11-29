
from nlp_agent import understand_request

message = """
Find me a flight from Delhi to Bengaluru under 8000 rupees.
I prefer morning flights, good ratings and no layovers.
Price matters more than speed.
"""

request = understand_request(message)

print("Extracted flight request:")
print(request.model_dump())
