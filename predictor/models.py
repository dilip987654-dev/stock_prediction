from django.db import models
from django.contrib.auth.models import User

NIFTY50_SYMBOLS = [
    ('RELIANCE', 'Reliance Industries'), ('TCS', 'Tata Consultancy Services'),
    ('INFY', 'Infosys'), ('HDFCBANK', 'HDFC Bank'), ('ICICIBANK', 'ICICI Bank'),
    ('HINDUNILVR', 'Hindustan Unilever'), ('BAJFINANCE', 'Bajaj Finance'),
    ('SBIN', 'State Bank of India'), ('BHARTIARTL', 'Bharti Airtel'),
    ('WIPRO', 'Wipro'), ('ITC', 'ITC Limited'), ('AXISBANK', 'Axis Bank'),
    ('KOTAKBANK', 'Kotak Mahindra Bank'), ('LT', 'Larsen & Toubro'),
    ('SUNPHARMA', 'Sun Pharmaceutical'), ('TITAN', 'Titan Company'),
    ('ULTRACEMCO', 'UltraTech Cement'), ('ASIANPAINT', 'Asian Paints'),
    ('MARUTI', 'Maruti Suzuki'), ('POWERGRID', 'Power Grid Corporation'),
]

class PredictionHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    symbol = models.CharField(max_length=20, default='RELIANCE')
    open_price = models.FloatField()
    high_price = models.FloatField()
    low_price = models.FloatField()
    close_price = models.FloatField()
    volume = models.FloatField()
    ma_10 = models.FloatField()
    ma_20 = models.FloatField()
    ma_50 = models.FloatField()
    ema_12 = models.FloatField()
    ema_26 = models.FloatField()
    macd = models.FloatField()
    rsi = models.FloatField()
    volume_ma = models.FloatField()
    predicted_price = models.FloatField()
    signal = models.CharField(max_length=10, default='HOLD')  # BUY / SELL / HOLD
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.symbol} - ₹{self.predicted_price:.2f}"
