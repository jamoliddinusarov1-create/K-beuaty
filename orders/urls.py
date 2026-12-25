from django.conf import settings
from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from .views import PaymeWebhookView, ClickWebhookView, UzumWebhookView

# Faqat kaliti sozlangan to'lov tizimlarining webhook manzili ochiladi
urlpatterns = []

if 'PAYME' in settings.PAYTECHUZ:
    urlpatterns.append(path('webhook/payme/', csrf_exempt(PaymeWebhookView.as_view()), name='payme_webhook'))

if 'CLICK' in settings.PAYTECHUZ:
    urlpatterns.append(path('webhook/click/', csrf_exempt(ClickWebhookView.as_view()), name='click_webhook'))

if 'UZUM' in settings.PAYTECHUZ:
    urlpatterns.append(path('webhook/uzum/<str:action>/', csrf_exempt(UzumWebhookView.as_view()), name='uzum_webhook'))
