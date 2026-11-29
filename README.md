# CartPole Reinforcement Learning Game

A reinforcement learning project using Gymnasium's `CartPole-v1` environment and `stable-baselines3` (PPO), supporting AI playback and manual keyboard control.

## Setup

Create and activate a virtual environment, then install dependencies:

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

## Usage

Train the agent:
python cartpole_app.py train --timesteps 50000

Watch the AI play:
python cartpole_app.py play --episodes 5

Play manually with left and right arrow keys:
python cartpole_app.py play --manual --episodes 3
