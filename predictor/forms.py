from django import forms

SYMBOL_CHOICES = [
    ('RELIANCE','Reliance Industries'),('TCS','TCS'),('INFY','Infosys'),
    ('HDFCBANK','HDFC Bank'),('ICICIBANK','ICICI Bank'),('SBIN','SBI'),
    ('BHARTIARTL','Bharti Airtel'),('WIPRO','Wipro'),('ITC','ITC'),
    ('AXISBANK','Axis Bank'),('KOTAKBANK','Kotak Mahindra Bank'),
    ('LT','Larsen & Toubro'),('SUNPHARMA','Sun Pharma'),('TITAN','Titan'),
    ('ULTRACEMCO','UltraTech Cement'),('ASIANPAINT','Asian Paints'),
    ('MARUTI','Maruti Suzuki'),('POWERGRID','Power Grid'),
    ('HINDUNILVR','Hindustan Unilever'),('BAJFINANCE','Bajaj Finance'),
]

def _field(ph, val=0.0):
    return forms.FloatField(
        initial=val,
        widget=forms.NumberInput(attrs={
            'class': 'form-input', 'placeholder': ph,
            'step': '0.01', 'min': '0',
        })
    )

class PredictionForm(forms.Form):
    symbol    = forms.ChoiceField(choices=SYMBOL_CHOICES,
                  widget=forms.Select(attrs={'class': 'form-input'}))
    Open      = _field('Open Price (₹)', 2500.0)
    High      = _field('High Price (₹)', 2550.0)
    Low       = _field('Low Price (₹)', 2480.0)
    Close     = _field('Close Price (₹)', 2520.0)
    Volume    = _field('Volume', 1500000)
    MA_10     = _field('10-Day Moving Avg (₹)', 2490.0)
    MA_20     = _field('20-Day Moving Avg (₹)', 2470.0)
    MA_50     = _field('50-Day Moving Avg (₹)', 2430.0)
    EMA_12    = _field('12-Day EMA (₹)', 2500.0)
    EMA_26    = _field('26-Day EMA (₹)', 2460.0)
    MACD      = _field('MACD Value', 40.0)
    RSI       = _field('RSI (0–100)', 58.0)
    Volume_MA = _field('10-Day Volume MA', 1400000)
