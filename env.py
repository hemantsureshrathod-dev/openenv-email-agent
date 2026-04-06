from pydantic import BaseModel
import random

# What agent sees
class Observation(BaseModel):
    email: str
    customer_sentiment: str

# What agent does
class Action(BaseModel):
    category: str
    priority: str
    response: str

class EmailEnv:
    def __init__(self):
        self.emails = [
            {"text": "My order is delayed!", "sentiment": "angry"},
            {"text": "I want a refund", "sentiment": "angry"},
            {"text": "Thank you so much!", "sentiment": "happy"},
            {"text": "Can you help me track my order?", "sentiment": "neutral"}
        ]
        self.current = None

    def reset(self):
        self.current = random.choice(self.emails)
        return Observation(
            email=self.current["text"],
            customer_sentiment=self.current["sentiment"]
        )

    def step(self, action: Action):
        reward = 0

        # Rule 1: Angry → High priority
        if self.current["sentiment"] == "angry" and action.priority == "high":
            reward += 0.4

        # Rule 2: Refund mention
        if "refund" in self.current["text"].lower() and "refund" in action.response.lower():
            reward += 0.3

        # Rule 3: Apology tone
        if "sorry" in action.response.lower():
            reward += 0.3

        done = True

        return self.reset(), reward, done, {}

    def state(self):
        return self.current