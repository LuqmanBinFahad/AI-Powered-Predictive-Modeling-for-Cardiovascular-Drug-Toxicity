# AI-Powered Predictive Modeling for Cardiovascular Drug Toxicity

## Project Overview
This project develops a machine learning model to predict the likelihood of cardiovascular adverse drug reactions (ADRs) for drug candidates.

## Project Structure
```
├── data/               # Data storage
├── models/            # Saved model files
├── src/               # Source code
│   ├── data_loader.py     # Data loading and preprocessing
│   ├── model.py           # ML model implementation
│   └── visualization.py   # Visualization utilities
└── main.py            # Main execution script
```

## Setup
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the project:
```bash
python main.py
```

## Features
- Data integration from FAERS and chemical structure databases
- Machine learning models: Random Forest and Neural Networks
- Visualization tools for model analysis
- Feature importance analysis

## Dependencies
- Data Handling: Pandas, NumPy
- Machine Learning: Scikit-learn, PyTorch, TensorFlow
- Chemical Analysis: RDKit, DeepChem
- Visualization: Matplotlib, Seaborn
