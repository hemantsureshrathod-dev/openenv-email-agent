from env import EmailEnv, Action

env = EmailEnv()

obs = env.reset()
print("Observation:", obs)

action = Action(
    category="complaint",
    priority="high",
    response="Sorry for the inconvenience. We will process your refund."
)

obs, reward, done, _ = env.step(action)

print("New Observation:", obs)
print("Reward:", reward)