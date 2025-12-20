FAQ_RULES = {
    "what is ai": "Artificial Intelligence is the simulation of human intelligence by machines.",
    "what is machine learning": "Machine Learning is a subset of AI that allows systems to learn from data.",
    "college timings": "The college operates from 9:00 AM to 5:00 PM.",
    "office hours": "Office hours are from 10:00 AM to 4:00 PM."
}

def check_rules(query: str):
    query = query.lower()
    for key, answer in FAQ_RULES.items():
        if key in query:
            return answer
    return None
