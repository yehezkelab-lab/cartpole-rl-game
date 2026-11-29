\# CartPole Reinforcement Learning Game



A reinforcement learning project using Gymnasium's CartPole-v1 environment and stable-baselines3 (PPO), supporting both AI playback and manual keyboard control.



\## Setup



1\. Create and activate a virtual environment:

&#x20;  python -m venv .venv

&#x20;  .\\.venv\\Scripts\\Activate.ps1



2\. Install dependencies:

&#x20;  pip install -r requirements.txt



\## Usage



Train the agent:

python cartpole\_app.py train --timesteps 50000



Watch the AI play:

python cartpole\_app.py play --episodes 5



Play manually with left and right arrow keys:

python cartpole\_app.py play --manual --episodes 3

