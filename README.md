![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white)
![PYTHIA8](https://img.shields.io/badge/PYTHIA8-Physics%20Simulation-orange)

## Pythia + Python project
Particle collision simulation with AI analysis

# What is Pythia?

# Pythia8
is a particle physics event generator used at CERN and in experiments such as ATLAS, CMS and LHCb.
Allows to simulate proton-proton collisions, particle decays, and physics processes beyond the Standard Model (such as SUSY).

# Objective: Create a simulation where the desired particles and background are filtered
1. Particle collision simulation in pythia
**Higgs boson decay events (H → μ⁺μ⁻)** from **background Drell–Yan processes (Z/γ* → μ⁺μ⁻)**.
- no background
- With background
2. take the data to CSV


# Requirements
 Before you start, make sure you have installed:
1.Miniconda or Anaconda
2.Python 3.9
3.Git (to clone the repository)

# Installation
1. Clone this repository
`git clone https://github.com/amilcartorres1000-web/Pythia-P1.git`
`cd Pythia-P1`

2.  Create a conda environment
`conda create -n pythia_env python=3.10 -y`
`conda activate pythia_env`

3. Install Pythia8 from conda-forge
`conda install -c conda-forge pythia8 -y`

4.  Install Python dependencies (Optional - will be useful in the future)
`pip install numpy pandas matplotlib scikit-learn torch`

# Run
`python proton-proton-my.py`
or
`python proton-proton-without-bg.py`

! If you use CERN datasets (ROOT or CSV), be sure to convert them first with *`uproot`* or *`root_numpy`*
