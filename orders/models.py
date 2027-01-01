from django.conf import settings
from django.db import models
from django.utils import timezone

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Kutilmoqda'),
        ('paid', 'To\'landi'),
        ('cancelled', 'Bekor qilindi'),
        ('delivered', 'Yetkazildi'),
    )
    # Ro'yxatdan o'tmagan mijoz ham buyurtma bera oladi, unda bu maydon bo'sh qoladi
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, editable=False,
        on_delete=models.SET_NULL, related_name='orders'
    )
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Buyurtma #{self.id} - {self.full_name} ({self.amount})"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    # Mahsulot keyin o'chirilsa yoki narxi o'zgarsa ham, buyurtma tarixi saqlanib qoladi
    product = models.ForeignKey(
        'products.Product', null=True, on_delete=models.SET_NULL, related_name='+'
    )
    product_name = models.CharField(max_length=254)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()

    @property
    def subtotal(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.product_name} x {self.quantity}"
