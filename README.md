# 📈 StockSense AI — NIFTY50 Stock Market Prediction

A full Django web application integrating a trained **LSTM neural network** model for NIFTY50 stock price prediction.

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Copy your trained model
cp stock_lstm_model.h5 predictor/

# 3. Run migrations
python manage.py migrate

# 4. Create admin user
python manage.py createsuperuser

# 5. Start server
python manage.py runserver
```

Then open: **http://127.0.0.1:8000**

---

## 📁 Project Structure

```
stock_prediction/
├── manage.py
├── requirements.txt
├── README.md
│
├── stock_prediction/        # Main config
│   ├── settings.py
│   └── urls.py
│
├── accounts/                # Auth & profiles
│   ├── models.py            # UserProfile
│   ├── views.py             # register, login, logout, profile
│   ├── forms.py
│   └── signals.py
│
├── predictor/               # ML prediction engine
│   ├── models.py            # PredictionHistory
│   ├── views.py             # home, predict, results
│   ├── forms.py             # PredictionForm (14 features)
│   ├── ml_utils.py          # LSTM prediction logic
│   └── stock_lstm_model.h5  # ← Place your trained model here
│
├── templates/
│   ├── base.html
│   ├── accounts/
│   │   ├── register.html
│   │   ├── login.html
│   │   └── profile.html
│   └── predictor/
│       ├── home.html
│       ├── predict.html
│       └── results.html
│
└── static/
    └── css/style.css
```

---

## 🧠 ML Model Integration

The app uses `predictor/ml_utils.py` which:

1. **Loads** `stock_lstm_model.h5` (your trained model)
2. **Accepts** 14 features: Open, High, Low, Close, Volume, MA_10, MA_20, MA_50, EMA_12, EMA_26, MACD, RSI, Volume_MA, Symbol
3. **Creates** a 60-step time sequence
4. **Returns** predicted next-day close price + BUY/SELL/HOLD signal + confidence

If the `.h5` model is not present, a **smart simulation engine** runs instead, using technical indicator logic to produce realistic outputs.

### To use the real model:
```bash
# Copy the trained model into the predictor app folder
cp /path/to/stock_lstm_model.h5 predictor/

# Also save your fitted scalers (add to ml_utils.py):
# import joblib
# scaler_X = joblib.load('predictor/scaler_X.pkl')
# scaler_y = joblib.load('predictor/scaler_y.pkl')
```

---

## 🌐 Pages

| URL | Page | Auth Required |
|-----|------|--------------|
| `/` | Home + Market Overview | No |
| `/predict/` | Stock Prediction Form | ✅ Yes |
| `/results/` | Prediction History | ✅ Yes |
| `/accounts/register/` | Register | No |
| `/accounts/login/` | Login | No |
| `/accounts/profile/` | My Profile | ✅ Yes |
| `/admin/` | Django Admin | ✅ Staff |

---

## ⚠️ Disclaimer
Predictions are for **educational purposes only**. Not financial advice.
