from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from orders.models import Order
from products.models import Product

FORM = {'full_name': 'Ali Valiyev', 'phone_number': '+998901234567', 'address': 'Toshkent'}


class MyOrdersTests(TestCase):
    def setUp(self):
        self.url = reverse('my_orders')
        self.product = Product.objects.create(
            name='Krem', slug='krem', description='-', price=50000
        )
        self.user = get_user_model().objects.create_user('ali', password='x')

    def make_order(self, client):
        client.post(reverse('add_to_bag', args=[self.product.pk]), {'quantity': 2})
        client.post(reverse('checkout'), FORM)
        return Order.objects.latest('pk')

    def orders(self, client):
        return list(client.get(self.url).context['orders'])

    def test_guest_sees_only_own_orders(self):
        order = self.make_order(self.client)
        self.assertIsNone(order.user)
        self.assertContains(self.client.get(self.url), 'Krem × 2')
        self.assertEqual(self.orders(self.client_class()), [])

    def test_user_sees_orders_from_any_device(self):
        self.client.force_login(self.user)
        order = self.make_order(self.client)
        self.assertEqual(order.user, self.user)

        other_device = self.client_class()
        other_device.force_login(self.user)
        self.assertEqual(self.orders(other_device), [order])

        stranger = self.client_class()
        stranger.force_login(get_user_model().objects.create_user('vali', password='x'))
        self.assertEqual(self.orders(stranger), [])
