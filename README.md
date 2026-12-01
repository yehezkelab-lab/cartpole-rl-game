# CartPole RL

Train, watch, and play **CartPole-v1** with Gymnasium and Stable-Baselines3 (`PPO`).

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage
| Mode | Command |
| :--- | :--- |
| Train | `python cartpole_app.py train --timesteps 50000` |
| AI Play | `python cartpole_app.py play --episodes 5` |
| Manual | `python cartpole_app.py play --manual --episodes 3` |
