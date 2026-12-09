# K-Beauty (UzShop) — internet-do'kon

Django'da yozilgan internet-do'kon: mahsulotlar katalogi, savat, buyurtma berish va O'zbekiston to'lov tizimlari (Payme, Click, Uzum) uchun webhook'lar.

**Muallif:** Jamoliddin O'sarov

**Texnologiyalar:** Django 5 · PostgreSQL · django-allauth · Jazzmin · paytechuz

## Imkoniyatlar

- **Katalog:** kategoriyalar va mahsulotlar (rasm, narx, mavjudligi), mahsulot sahifasi slug orqali.
- **Savat:** sessiyada saqlanadi; mahsulot qo'shish, sonini o'zgartirish, o'chirish. Savat ma'lumoti context processor orqali barcha sahifalarda ko'rinadi.
- **Buyurtma:** checkout formasi (ism, telefon, manzil), buyurtma holati (`pending` va boshqalar).
- **Foydalanuvchilar:** django-allauth orqali ro'yxatdan o'tish, kirish va chiqish.
- **Admin panel:** Jazzmin mavzusi bilan qulay boshqaruv paneli.
- **To'lovlar:** paytechuz kutubxonasi orqali Payme, Click va Uzum webhook'lari (`/orders/webhook/...`).

## Ishga tushirish

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env        # SECRET_KEY va baza parolini kiriting
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

PostgreSQL bazasini oldindan yarating:

```bash
sudo -u postgres psql -c "CREATE USER uzshop_user WITH PASSWORD 'your_password';"
sudo -u postgres psql -c "CREATE DATABASE uzshop_db OWNER uzshop_user;"
```

Sayt: `http://127.0.0.1:8000`, admin panel: `http://127.0.0.1:8000/admin/`.

## Loyiha tuzilishi

```
uzshop_config/   # sozlamalar (.env dan o'qiladi), URL'lar
products/        # kategoriya va mahsulotlar
bag/             # sessiyadagi savat
checkout/        # buyurtma berish
orders/          # buyurtmalar va to'lov webhook'lari
templates/       # umumiy shablonlar va allauth sahifalari
```

## To'lov tizimlari

To'lov sozlamalari `uzshop_config/settings.py` dagi `PAYTECHUZ` blokida (hozircha izohda). Ishlatish uchun Payme, Click yoki Uzum'dan olingan merchant ma'lumotlarini kiriting va `PAYTECH_LICENSE_API_KEY` ni `.env` ga qo'shing.
