# CartPole Reinforcement Learning

Reinforcement learning project on **CartPole-v1** using [Gymnasium](https://gymnasium.farama.org/) and [Stable-Baselines3](https://stable-baselines3.readthedocs.io/) (PPO), supporting training, AI playback, and manual keyboard control.

## Overview

| Aspect | Details |
| :--- | :--- |
| **Environment** | CartPole-v1 - balance a pole on a moving cart by applying left or right force |
| **Algorithm** | Proximal Policy Optimization (PPO) via Stable-Baselines3 |
| **Modes** | Training, AI playback, and manual control via cartpole_app.py |

## Setup

1. Create a virtual environment using python -m venv .venv
2. Activate the environment using .\.venv\Scripts\Activate.ps1
3. Install dependencies using pip install -r requirements.txt

## Usage

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Train** | python cartpole_app.py train --timesteps 50000 | Train a PPO policy on CartPole-v1 |
| **AI Play** | python cartpole_app.py play --episodes 5 | Watch the trained agent run for 5 episodes |
| **Manual** | python cartpole_app.py play --manual --episodes 3 | Control the cart manually with Left and Right arrow keys |

## Project Structure

| File | Role |
| :--- | :--- |
| **cartpole_app.py** | Main script for training, AI playback, and manual mode |
| **requirements.txt** | Required Python packages |
| **README.md** | Project documentation |
