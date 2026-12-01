# CartPole Reinforcement Learning

Reinforcement learning project on **CartPole-v1** using [Gymnasium](https://gymnasium.farama.org/) and [Stable-Baselines3](https://stable-baselines3.readthedocs.io/) (`PPO`), supporting training, AI evaluation/playback, and manual keyboard control.

## Overview
- **Environment:** `CartPole-v1` (balance a pole on a moving cart by applying left or right force).
- **Algorithm:** Proximal Policy Optimization (`PPO`) via `stable-baselines3`.
- **Modes:** CLI workflows in `cartpole_app.py` for training, AI playback, and manual control.

## Setup
Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Train** | `python cartpole_app.py train --timesteps 50000` | Train a `PPO` policy on `CartPole-v1` |
| **AI Play** | `python cartpole_app.py play --episodes 5` | Watch the trained agent run for 5 episodes |
| **Manual** | `python cartpole_app.py play --manual --episodes 3` | Control the cart manually with Left/Right arrow keys |

## Project Structure
```text
cartpole-rl-game/
├── cartpole_app.py    # CLI entry point (train, play, manual)
├── requirements.txt   # Project dependencies
└── README.md          # Documentation
```
