import re

from django import forms
from orders.models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'phone_number', 'address']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Ism Familiya'}),
            'phone_number': forms.TextInput(attrs={'placeholder': '+998 XX XXX XX XX'}),
            'address': forms.TextInput(attrs={'placeholder': 'Yetkazish manzili'}),
        }

    def clean_phone_number(self):
        """Raqamni bitta ko'rinishga keltiradi: +998901234567"""
        digits = re.sub(r'[\s()+-]', '', self.cleaned_data['phone_number'])
        if re.fullmatch(r'[0-9]{9}', digits):
            digits = '998' + digits
        if not re.fullmatch(r'998[0-9]{9}', digits):
            raise forms.ValidationError("Raqamni +998 90 123 45 67 ko'rinishida kiriting")
        return '+' + digits
