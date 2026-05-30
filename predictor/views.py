from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PredictionForm
from .models import PredictionHistory
from .ml_utils import predict_next_day

# Dummy market data for home page
MARKET_OVERVIEW = [
    {'symbol': 'RELIANCE', 'name': 'Reliance', 'price': 2842.50, 'change': +1.24},
    {'symbol': 'TCS',      'name': 'TCS',       'price': 3780.20, 'change': -0.55},
    {'symbol': 'INFY',     'name': 'Infosys',   'price': 1542.80, 'change': +0.83},
    {'symbol': 'HDFCBANK', 'name': 'HDFC Bank', 'price': 1695.40, 'change': +0.32},
    {'symbol': 'SBIN',     'name': 'SBI',        'price': 823.60,  'change': +2.11},
    {'symbol': 'ICICIBANK','name': 'ICICI Bank', 'price': 1234.70, 'change': -0.18},
]

def home_view(request):
    recent_predictions = []
    if request.user.is_authenticated:
        recent_predictions = PredictionHistory.objects.filter(
            user=request.user).order_by('-created_at')[:5]
    return render(request, 'predictor/home.html', {
        'market': MARKET_OVERVIEW,
        'recent_predictions': recent_predictions,
    })


@login_required
def predict_view(request):
    result = None
    form = PredictionForm()

    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            symbol = data.pop('symbol')
            data['Symbol'] = symbol

            result = predict_next_day(data)

            # Save to history
            PredictionHistory.objects.create(
                user=request.user,
                symbol=symbol,
                open_price=data['Open'],
                high_price=data['High'],
                low_price=data['Low'],
                close_price=data['Close'],
                volume=data['Volume'],
                ma_10=data['MA_10'],
                ma_20=data['MA_20'],
                ma_50=data['MA_50'],
                ema_12=data['EMA_12'],
                ema_26=data['EMA_26'],
                macd=data['MACD'],
                rsi=data['RSI'],
                volume_ma=data['Volume_MA'],
                predicted_price=result['predicted_price'],
                signal=result['signal'],
                confidence=result['confidence'],
            )
            result['symbol'] = symbol
            result['close_price'] = data['Close']
            messages.success(request, 'Prediction generated successfully!')

    return render(request, 'predictor/predict.html', {'form': form, 'result': result})


@login_required
def results_view(request):
    predictions = PredictionHistory.objects.filter(user=request.user).order_by('-created_at')
    buy_count  = predictions.filter(signal='BUY').count()
    sell_count = predictions.filter(signal='SELL').count()
    hold_count = predictions.filter(signal='HOLD').count()
    return render(request, 'predictor/results.html', {
        'predictions': predictions,
        'buy_count': buy_count,
        'sell_count': sell_count,
        'hold_count': hold_count,
    })
