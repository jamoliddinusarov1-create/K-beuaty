from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from checkout.forms import OrderForm
from orders.models import Order
from products.models import Product

FORM = {'full_name': 'Ali Valiyev', 'phone_number': '+998901234567', 'address': 'Toshkent'}


class CheckoutTests(TestCase):
    def setUp(self):
        self.cream = Product.objects.create(
            name='Krem', slug='krem', description='-', price=50000
        )
        self.mask = Product.objects.create(
            name='Niqob', slug='niqob', description='-', price=12000
        )

    def add(self, product, quantity):
        self.client.post(
            reverse('add_to_bag', args=[product.pk]), {'quantity': quantity}
        )

    def make_order(self):
        self.add(self.cream, 2)
        self.add(self.mask, 1)
        response = self.client.post(reverse('checkout'), FORM)
        order = Order.objects.get()
        self.assertRedirects(response, reverse('checkout_success', args=[order.pk]))
        return order

    def test_order_keeps_its_items(self):
        order = self.make_order()
        self.assertEqual(order.amount, 112000)
        self.assertEqual(
            list(order.items.order_by('pk').values_list('product_name', 'price', 'quantity')),
            [('Krem', 50000, 2), ('Niqob', 12000, 1)],
        )
        self.assertEqual(self.client.session['bag'], {})

    def test_history_survives_product_changes(self):
        order = self.make_order()
        self.mask.delete()
        Product.objects.filter(pk=self.cream.pk).update(price=1)
        self.assertEqual(sum(item.subtotal for item in order.items.all()), 112000)

    def test_success_page_is_private_and_lists_items(self):
        order = self.make_order()
        url = reverse('checkout_success', args=[order.pk])
        self.assertContains(self.client.get(url), 'Krem × 2')
        self.assertEqual(self.client_class().get(url).status_code, 404)

    def test_invalid_form_keeps_bag(self):
        self.add(self.cream, 1)
        response = self.client.post(reverse('checkout'), {**FORM, 'phone_number': ''})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Order.objects.exists())
        self.assertEqual(len(self.client.session['bag']), 1)

    def test_empty_bag_redirects(self):
        self.assertRedirects(self.client.get(reverse('checkout')), reverse('products'))

    def test_admin_sees_items(self):
        order = self.make_order()
        admin = get_user_model().objects.create_superuser('admin', 'a@example.com', 'x')
        self.client.force_login(admin)
        response = self.client.get(reverse('admin:orders_order_change', args=[order.pk]))
        self.assertContains(response, 'Niqob')

    def test_phone_number_is_normalized(self):
        for phone in ('+998 90 123-45-67', '998(90)1234567', '901234567'):
            form = OrderForm({**FORM, 'phone_number': phone})
            self.assertTrue(form.is_valid(), phone)
            self.assertEqual(form.cleaned_data['phone_number'], '+998901234567')

    def test_wrong_phone_number_is_rejected(self):
        for phone in ('123', 'telefon', '+7 900 123 45 67', '+998 90 123 45 6'):
            self.assertFalse(OrderForm({**FORM, 'phone_number': phone}).is_valid(), phone)
