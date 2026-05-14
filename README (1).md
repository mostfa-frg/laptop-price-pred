# 💻 Laptop Price Prediction

A machine learning web app that predicts laptop prices based on specifications.

Built with **Streamlit** and a **Decision Tree Regressor** trained on ~1300 laptops.

## Features
- Predicts price from specs like RAM, CPU, GPU, Storage, Screen, etc.
- Clean preprocessing pipeline using `scikit-learn`

## How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Files
| File | Description |
|------|-------------|
| `app.py` | Streamlit web app |
| `laptop_price_model_tree.pkl` | Trained pipeline (preprocessor + model) |
| `laptopData.csv` | Raw dataset |
| `labpip.ipynb` | Training notebook |

## Model
- Algorithm: Decision Tree Regressor
- R² Score: ~0.74
- Pipeline: Median imputation → StandardScaler (num) + OneHotEncoder (cat)
