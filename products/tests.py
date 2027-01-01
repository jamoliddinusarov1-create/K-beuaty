from decimal import Decimal

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from products.models import Category, Product
from products.templatetags.money import som


class MoneyTests(SimpleTestCase):
    def test_som(self):
        self.assertEqual(som(Decimal('50000.00')), "50\u00a0000 so'm")
        self.assertEqual(som(Decimal('1234567.50')), "1\u00a0234\u00a0567,50 so'm")
        self.assertEqual(som(0), "0 so'm")


class ProductPageTests(TestCase):
    def setUp(self):
        self.cream = Product.objects.create(
            name='Krem', slug='krem', description='Namlovchi', price=50000
        )

    def test_price_is_readable(self):
        response = self.client.get(reverse('products'))
        self.assertContains(response, '50\u00a0000')

    def test_sold_out_product_has_no_buy_button(self):
        url = reverse('product_detail', args=['krem'])
        add_url = reverse('add_to_bag', args=[self.cream.pk])
        self.assertContains(self.client.get(url), add_url)
        Product.objects.update(in_stock=False)
        response = self.client.get(url)
        self.assertNotContains(response, add_url)
        self.assertContains(response, 'Hozircha sotuvda')

    def test_search_and_category_filter(self):
        masks = Category.objects.create(name='Niqoblar', slug='niqoblar')
        Category.objects.create(name="Bo'sh", slug='bosh')
        mask = Product.objects.create(
            name='Niqob', slug='niqob', description='Yuz uchun', price=1, category=masks
        )

        def found(**params):
            return list(self.client.get(reverse('products'), params).context['products'])

        self.assertEqual(found(), [mask, self.cream])
        self.assertEqual(found(q='krem'), [self.cream])
        self.assertEqual(found(q='yuz'), [mask])
        self.assertEqual(found(category='niqoblar'), [mask])
        self.assertEqual(found(q='krem', category='niqoblar'), [])

        response = self.client.get(reverse('products'), {'q': 'yoq'})
        self.assertContains(response, 'Mahsulot topilmadi')
        self.assertEqual(list(response.context['categories']), [masks])
