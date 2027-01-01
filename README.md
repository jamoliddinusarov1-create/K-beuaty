# K-Beauty internet-do'koni

Koreya kosmetikasi do'koni uchun Django'da yozilgan sayt: mijoz mahsulotni tanlaydi, savatga qo'shadi va buyurtma beradi, sotuvchi hammasini admin paneldan boshqaradi.

## Imkoniyatlar

- Mahsulotlar ro'yxati, qidiruv, kategoriya bo'yicha filtr va har bir mahsulot sahifasi
- Savat: qo'shish, miqdorini o'zgartirish, olib tashlash
- Buyurtma berish, uni faqat bergan mijoz ko'ra oladi
- Buyurtmada qaysi mahsulot, qancha va qaysi narxda olingani saqlanadi, sotuvchi buni admin panelda ko'radi
- "Buyurtmalarim" sahifasi: buyurtmalar tarixi va holati
- Ro'yxatdan o'tish va kirish (django-allauth)
- Jazzmin admin paneli: mahsulot, kategoriya va buyurtmalar
- Payme, Click va Uzum uchun webhook kodi (paytechuz)

> To'lov kalitlari kiritilmaguncha webhook manzillari yoqilmaydi. Saytda onlayn to'lov tugmasi hali yo'q, buyurtma "Kutilmoqda" holatida saqlanadi.

## Texnologiyalar

Python, Django 5.2, PostgreSQL, django-allauth, Jazzmin, paytechuz, Bootstrap 5

## Ishga tushirish

PostgreSQL ishlab turishi kerak. Avval baza va foydalanuvchi yarating (`psql` ichida):

```sql
CREATE USER uzshop_user WITH PASSWORD 'password';
CREATE DATABASE uzshop_db OWNER uzshop_user;
```

Keyin:

```bash
git clone https://github.com/jamoliddinusarov1-create/K-beuaty.git
cd K-beuaty

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env   # qiymatlarni o'zingizniki bilan almashtiring
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Sayt: http://127.0.0.1:8000
- Admin panel: http://127.0.0.1:8000/admin/

Baza boshida bo'sh bo'ladi: kategoriya va mahsulotlarni admin panelda qo'shing.

## Testlar

Testlar xotiradagi SQLite bazasida ishlaydi, PostgreSQL kerak emas.

```bash
python manage.py test --settings=uzshop_config.test_settings
```

## Loyiha tuzilishi

```
products/        # mahsulot va kategoriyalar
bag/             # savat
checkout/        # buyurtma formasi
orders/          # buyurtmalar va to'lov webhook'lari
templates/       # umumiy sahifalar
uzshop_config/   # sozlamalar
```
