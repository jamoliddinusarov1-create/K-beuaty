from django.test import TestCase
from django.urls import reverse

from products.models import Product


class BagTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Krem', slug='krem', description='-', price=50000
        )

    def add(self, quantity=1, redirect_url='/products/', product=None):
        return self.client.post(
            reverse('add_to_bag', args=[(product or self.product).pk]),
            {'quantity': quantity, 'redirect_url': redirect_url},
        )

    def bag(self):
        return self.client.session.get('bag', {})

    def test_add_sums_quantity(self):
        self.add(1)
        self.assertRedirects(self.add(2), '/products/')
        self.assertEqual(self.bag(), {str(self.product.pk): 3})

    def test_invalid_quantity_is_ignored(self):
        for quantity in ('', 'abc', '0', '-5'):
            self.assertEqual(self.add(quantity).status_code, 302)
        self.assertEqual(self.bag(), {})

    def test_quantity_has_upper_limit(self):
        self.add(1000)
        self.assertEqual(self.bag(), {str(self.product.pk): 99})

    def test_redirect_to_other_site_is_blocked(self):
        response = self.add(redirect_url='https://evil.example/')
        self.assertRedirects(response, reverse('view_bag'))

    def test_out_of_stock_product_cannot_be_added(self):
        sold_out = Product.objects.create(
            name='Niqob', slug='niqob', description='-', price=1, in_stock=False
        )
        self.assertEqual(self.add(product=sold_out).status_code, 404)

    def test_get_request_does_not_change_bag(self):
        self.add()
        for name in ('add_to_bag', 'adjust_bag', 'remove_from_bag'):
            url = reverse(name, args=[self.product.pk])
            self.assertEqual(self.client.get(url).status_code, 405)
        self.assertEqual(self.bag(), {str(self.product.pk): 1})

    def test_adjust_and_remove(self):
        self.add()
        adjust = reverse('adjust_bag', args=[self.product.pk])
        remove = reverse('remove_from_bag', args=[self.product.pk])
        self.client.post(adjust, {'quantity': 4})
        self.assertEqual(self.bag(), {str(self.product.pk): 4})
        self.client.post(adjust, {'quantity': 0})
        self.assertEqual(self.bag(), {})
        # Savatda yo'q mahsulotni yana o'chirish xato bermaydi
        self.assertRedirects(self.client.post(remove), reverse('view_bag'))
        self.assertRedirects(self.client.post(adjust, {'quantity': 0}), reverse('view_bag'))

    def test_deleted_product_does_not_break_pages(self):
        self.add()
        self.product.delete()
        response = self.client.get(reverse('products'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['product_count'], 0)
        self.assertRedirects(self.client.get(reverse('checkout')), reverse('products'))

    def test_bag_page_has_quantity_form(self):
        self.add(2)
        response = self.client.get(reverse('view_bag'))
        self.assertContains(response, reverse('adjust_bag', args=[self.product.pk]))
        self.assertContains(response, 'name="quantity" value="2"')
