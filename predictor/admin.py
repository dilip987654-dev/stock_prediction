from django.contrib import admin
from .models import PredictionHistory

@admin.register(PredictionHistory)
class PredictionHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'symbol', 'close_price', 'predicted_price', 'signal', 'confidence', 'created_at']
    list_filter = ['signal', 'symbol']
    search_fields = ['user__username', 'symbol']
