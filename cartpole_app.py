import argparse
import os
import gymnasium as gym
from stable_baselines3 import PPO

try:
    import pygame
except ImportError:
    pygame = None

MODEL_PATH = "models/ppo_cartpole.zip"


def train_agent(timesteps: int = 50_000) -> None:
    os.makedirs("models", exist_ok=True)
    env = gym.make("CartPole-v1")
    model = PPO("MlpPolicy", env, verbose=1)
    model.learn(total_timesteps=timesteps)
    model.save(MODEL_PATH)
    env.close()
    print(f"המודל נשמר בהצלחה ב-{MODEL_PATH}")


def run_game(use_ai: bool = True, episodes: int = 5) -> None:
    env = gym.make("CartPole-v1", render_mode="human")
    model = PPO.load(MODEL_PATH) if (use_ai and os.path.exists(MODEL_PATH)) else None

    if use_ai and model is None:
        print("לא נמצא מודל מאומן. עובר לשליטה ידנית (או אקראית אם אין pygame).")
        use_ai = False

    for ep in range(1, episodes + 1):
        obs, _ = env.reset()
        total_reward = 0.0
        terminated = False
        truncated = False

        while not (terminated or truncated):
            if use_ai:
                action, _ = model.predict(obs, deterministic=True)
                action = int(action)
            elif pygame is not None:
                pygame.event.pump()
                keys = pygame.key.get_pressed()
                if keys[pygame.K_RIGHT]:
                    action = 1
                elif keys[pygame.K_LEFT]:
                    action = 0
                else:
                    action = env.action_space.sample()
            else:
                action = env.action_space.sample()

            obs, reward, terminated, truncated, _ = env.step(action)
            total_reward += float(reward)

        print(f"פרק {ep}: ניקוד מצטבר = {total_reward:.0f}")

    env.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CartPole RL Game")
    parser.add_argument("mode", choices=["train", "play"], help="בחר train או play")
    parser.add_argument("--timesteps", type=int, default=50_000)
    parser.add_argument("--manual", action="store_true", help="שליטה ידנית במקשים")
    parser.add_argument("--episodes", type=int, default=5)
    args = parser.parse_args()

    if args.mode == "train":
        train_agent(timesteps=args.timesteps)
    else:
        run_game(use_ai=not args.manual, episodes=args.episodes)