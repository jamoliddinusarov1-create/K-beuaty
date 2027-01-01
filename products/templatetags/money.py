from django import template

register = template.Library()


@register.filter
def som(value):
    """50000.00 -> 50 000 so'm. Tiyin bo'lsagina kasr qismi ko'rsatiladi"""
    text = f"{value:,.2f}".replace(",", "\u00a0").replace(".", ",")
    return f"{text.removesuffix(',00')} so'm"
