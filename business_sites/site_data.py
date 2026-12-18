"""Fermer mahsulotlari: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'farm-products',
 'title': 'Fermer mahsulotlari',
 'category': 'Bog‘dan va fermadan to‘g‘ridan-to‘g‘ri',
 'color': '#4c8c2b',
 'hero': 'Bugun terilgan, ertaga dasturxoningizda',
 'description': 'Sut, tuxum, asal, mavsumiy meva va sabzavotlar Toshkent viloyatidagi xo‘jaligimizdan. Haftalik savat va bir martalik buyurtma.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Buyurtma har kuni, yetkazish seshanba va shanba',
 'fonts': 'family=Bitter:wght@500;700;800&family=Cabin:wght@400;500;600',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Mahsulotlar',
            'cta': 'Buyurtma berish',
            'item': 'Buyurtma',
            'contact': 'Buyurtma berish',
            'contact_text': 'Mahsulot, miqdor va yetkazish kunini yozing. Bir kun oldin qo‘ng‘iroq qilib tasdiqlaymiz.',
            'catalog_text': 'Narxlar mavsumga qarab o‘zgaradi. Haftalik savatga obuna bo‘lganlarga 10% chegirma.',
            'details': 'Buyurtma',
            'submit': 'Buyurtma berish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Xo‘jalikka mehmonga keling',
            'visit_text': 'Shanba kunlari ekskursiya: bolalar sigir sog‘ishni ko‘rishi mumkin.',
            'search': 'Sut, asal, olma...',
            'note': ''},
 'items': [('Sigir suti', 'Ertalab sog‘ilgan, shisha idishda.', '14 000 so‘m / l', 'Sut mahsulotlari', '1 litr'),
           ('Qatiq', 'Uy usulida, 0,5 l.', '12 000 so‘m', 'Sut mahsulotlari', '0,5 litr'),
           ('Tuxum', 'Erkin yuradigan tovuqlardan.', '25 000 so‘m', 'Tuxum va asal', '10 dona'),
           ('Tog‘ asali', 'Bo‘ston tog‘laridan.', '120 000 so‘m', 'Tuxum va asal', '1 kg'),
           ('Haftalik savat', 'Mavsumiy sabzavot va meva, 5 kg.', '150 000 so‘m', 'Savatlar', 'har hafta')],
 'faq': [('Yetkazish qachon?', 'Seshanba va shanba kunlari, 10:00–18:00. Buyurtma bir kun oldin qabul qilinadi.'),
         ('Kimyoviy o‘g‘it ishlatasizmi?', 'Yo‘q. Go‘ng va kompost ishlatamiz. Tekshirish uchun xo‘jalikka kelishingiz mumkin.'),
         ('Idishni qaytarsam bo‘ladimi?', 'Ha, shisha idishni qaytarsangiz, keyingi buyurtmada 2 000 so‘m chegirma.')]}
