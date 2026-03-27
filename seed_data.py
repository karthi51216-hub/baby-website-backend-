"""
Run this to populate DB with sample data + real images:
    python manage.py shell < seed_data.py
"""

import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baby_api.settings')
django.setup()

from products.models import Product, Category
from django.utils.text import slugify

print("🌱 Seeding database with products + images...")

# Categories
categories_data = [
    {'name': 'Clothing',  'description': 'Comfortable and stylish baby clothing'},
    {'name': 'Toys',      'description': 'Safe and fun toys for babies'},
    {'name': 'Feeding',   'description': 'Feeding essentials for your baby'},
    {'name': 'Skincare',  'description': 'Gentle skincare products for baby skin'},
    {'name': 'Gear',      'description': 'Strollers, carriers and baby gear'},
    {'name': 'Safety',    'description': 'Baby proofing and safety products'},
    {'name': 'Newborn',   'description': 'Essential products for newborns'},
]

for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(
        name=cat_data['name'],
        defaults={'slug': slugify(cat_data['name']), 'description': cat_data['description']}
    )
    print(f"  {'✅ Created' if created else '⏭  Exists'}: Category — {cat.name}")

# Products with real Unsplash image URLs
products_data = [
    # ─── Clothing ─────────────────────────────────────────────
    {
        'name': 'Organic Cotton Onesie Set',
        'category': 'Clothing',
        'price': 699, 'original_price': 999, 'discount_percent': 30,
        'stock': 50, 'is_featured': True, 'is_new': True,
        'rating': 4.8, 'reviews_count': 124,
        'image_url': 'https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=500&auto=format&fit=crop',
        'description': 'Ultra-soft 100% organic cotton onesie set. Pack of 3, perfect for newborns. GOTS certified, gentle on delicate baby skin.',
        'specifications': {'Material': '100% Organic Cotton', 'Age': '0-6 months', 'Pack': '3 pieces', 'Wash': 'Machine washable'},
    },
    {
        'name': 'Baby Winter Romper',
        'category': 'Clothing',
        'price': 899, 'original_price': 1299, 'discount_percent': 31,
        'stock': 30, 'is_featured': True,
        'rating': 4.6, 'reviews_count': 89,
        'image_url': 'https://images.unsplash.com/photo-1519689680058-324335c77eba?w=500&auto=format&fit=crop',
        'description': 'Warm and cozy winter romper with fleece lining. Features easy snap buttons for quick diaper changes.',
        'specifications': {'Material': 'Fleece + Cotton blend', 'Age': '3-12 months', 'Closure': 'Snap buttons'},
    },
    {
        'name': 'Muslin Swaddle Blankets (Set of 4)',
        'category': 'Clothing',
        'price': 599, 'original_price': 799, 'discount_percent': 25,
        'stock': 80, 'is_new': True,
        'rating': 4.9, 'reviews_count': 210,
        'image_url': 'https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?w=500&auto=format&fit=crop',
        'description': 'Set of 4 breathable muslin swaddle blankets. Perfect for swaddling, nursing cover, tummy time, and stroller cover.',
        'specifications': {'Material': '100% Muslin Cotton', 'Size': '47x47 inches', 'Pack': '4 blankets'},
    },
    {
        'name': 'Baby Girl Floral Dress',
        'category': 'Clothing',
        'price': 749,
        'stock': 25, 'is_featured': True,
        'rating': 4.5, 'reviews_count': 67,
        'image_url': 'https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?w=500&auto=format&fit=crop',
        'description': 'Adorable floral print dress for baby girls. Soft cotton fabric with comfortable elastic waistband.',
        'specifications': {'Material': 'Cotton', 'Age': '6-18 months', 'Style': 'Floral print'},
    },

    # ─── Toys ──────────────────────────────────────────────────
    {
        'name': 'Soft Plush Teddy Bear',
        'category': 'Toys',
        'price': 449, 'original_price': 599, 'discount_percent': 25,
        'stock': 100, 'is_featured': True,
        'rating': 4.9, 'reviews_count': 345,
        'image_url': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=500&auto=format&fit=crop',
        'description': 'Ultra-soft plush teddy bear made from hypoallergenic materials. Perfect first stuffed animal for babies. CE certified safe.',
        'specifications': {'Material': 'Hypoallergenic plush', 'Height': '30 cm', 'Age': '0+', 'Safety': 'CE certified'},
    },
    {
        'name': 'Rainbow Stacking Rings',
        'category': 'Toys',
        'price': 349,
        'stock': 60, 'is_featured': True,
        'rating': 4.7, 'reviews_count': 178,
        'image_url': 'https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=500&auto=format&fit=crop',
        'description': 'Classic stacking rings toy in rainbow colors. Helps develop fine motor skills, color recognition and hand-eye coordination.',
        'specifications': {'Material': 'BPA-free plastic', 'Pieces': '6 rings + base', 'Age': '6 months+'},
    },
    {
        'name': 'Musical Activity Gym',
        'category': 'Toys',
        'price': 1999, 'original_price': 2499, 'discount_percent': 20,
        'stock': 20, 'is_featured': True, 'is_new': True,
        'rating': 4.8, 'reviews_count': 92,
        'image_url': 'https://images.unsplash.com/photo-1566004100631-35d015d6a491?w=500&auto=format&fit=crop',
        'description': 'Interactive play gym with music, lights and 5 hanging toys. Folds flat for easy storage. Develops sensory and motor skills.',
        'specifications': {'Material': 'Cotton + Plastic', 'Music': '10 melodies', 'Age': '0-12 months', 'Batteries': '3x AA'},
    },
    {
        'name': 'Wooden Shape Sorter',
        'category': 'Toys',
        'price': 549,
        'stock': 40,
        'rating': 4.6, 'reviews_count': 134,
        'image_url': 'https://images.unsplash.com/photo-1587654780291-39c9404d746b?w=500&auto=format&fit=crop',
        'description': 'Classic wooden shape sorter with 8 colorful shapes. Made from sustainable wood with non-toxic paint.',
        'specifications': {'Material': 'Sustainable wood', 'Pieces': '8 shapes', 'Age': '12 months+', 'Paint': 'Non-toxic'},
    },

    # ─── Feeding ───────────────────────────────────────────────
    {
        'name': 'Anti-Colic Feeding Bottles (Set of 3)',
        'category': 'Feeding',
        'price': 899, 'original_price': 1199, 'discount_percent': 25,
        'stock': 75, 'is_featured': True,
        'rating': 4.8, 'reviews_count': 267,
        'image_url': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=500&auto=format&fit=crop',
        'description': 'Advanced anti-colic system reduces air swallowing. BPA-free, clinically proven to reduce colic symptoms.',
        'specifications': {'Material': 'BPA-free plastic', 'Capacity': '150ml & 250ml', 'Pack': '3 bottles'},
    },
    {
        'name': 'Silicone Feeding Spoon Set',
        'category': 'Feeding',
        'price': 299,
        'stock': 120,
        'rating': 4.7, 'reviews_count': 189,
        'image_url': 'https://images.unsplash.com/photo-1607748862156-7c548e7e98f4?w=500&auto=format&fit=crop',
        'description': 'Soft silicone spoons perfect for weaning. Heat sensitive — changes color if food is too hot. Dishwasher safe.',
        'specifications': {'Material': 'Food-grade silicone', 'Pack': '5 spoons', 'Feature': 'Temperature sensitive', 'Age': '4 months+'},
    },
    {
        'name': 'Electric Breast Pump',
        'category': 'Feeding',
        'price': 3499, 'original_price': 4499, 'discount_percent': 22,
        'stock': 15, 'is_featured': True, 'is_new': True,
        'rating': 4.9, 'reviews_count': 78,
        'image_url': 'https://images.unsplash.com/photo-1632053002928-1919051ae00c?w=500&auto=format&fit=crop',
        'description': 'Hospital-grade double electric breast pump. Whisper quiet, 9 suction levels. Includes 2 breast shields, 4 bottles, and carry bag.',
        'specifications': {'Type': 'Double electric', 'Suction Levels': '9', 'Noise': '<45dB', 'Power': 'USB-C rechargeable'},
    },
    {
        'name': 'Baby Food Maker & Blender',
        'category': 'Feeding',
        'price': 2299, 'original_price': 2999, 'discount_percent': 23,
        'stock': 25, 'is_new': True,
        'rating': 4.6, 'reviews_count': 56,
        'image_url': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500&auto=format&fit=crop',
        'description': 'All-in-one baby food maker. Steam, blend, and warm in one device. Holds up to 4 portions. BPA-free.',
        'specifications': {'Capacity': '600ml', 'Functions': 'Steam + Blend + Warm', 'Material': 'BPA-free', 'Power': '400W'},
    },

    # ─── Skincare ──────────────────────────────────────────────
    {
        'name': 'Natural Baby Lotion',
        'category': 'Skincare',
        'price': 349,
        'stock': 90, 'is_featured': True,
        'rating': 4.8, 'reviews_count': 312,
        'image_url': 'https://images.unsplash.com/photo-1556228720-195a672e8a03?w=500&auto=format&fit=crop',
        'description': 'Dermatologist tested natural baby lotion with shea butter and chamomile. Fragrance-free, hypoallergenic formula.',
        'specifications': {'Size': '200ml', 'Key Ingredients': 'Shea butter, Chamomile', 'Fragrance': 'Free'},
    },
    {
        'name': 'Organic Baby Shampoo & Wash',
        'category': 'Skincare',
        'price': 299, 'original_price': 399, 'discount_percent': 25,
        'stock': 85,
        'rating': 4.7, 'reviews_count': 245,
        'image_url': 'https://images.unsplash.com/photo-1565108344629-ca7e2161e7a3?w=500&auto=format&fit=crop',
        'description': 'Gentle 2-in-1 shampoo and body wash with organic ingredients. Tear-free formula, suitable from birth.',
        'specifications': {'Size': '250ml', 'Formula': '2-in-1', 'Tears': 'Tear-free', 'Age': 'From birth'},
    },
    {
        'name': 'Diaper Rash Cream',
        'category': 'Skincare',
        'price': 249,
        'stock': 150,
        'rating': 4.9, 'reviews_count': 423,
        'image_url': 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=500&auto=format&fit=crop',
        'description': 'Fast-acting zinc oxide diaper rash cream. Forms a protective barrier, soothes and heals rash overnight.',
        'specifications': {'Size': '100g', 'Active': 'Zinc Oxide 40%', 'Recommended': 'Pediatrician recommended'},
    },

    # ─── Gear ──────────────────────────────────────────────────
    {
        'name': 'Lightweight Stroller',
        'category': 'Gear',
        'price': 12999, 'original_price': 16999, 'discount_percent': 24,
        'stock': 8, 'is_featured': True, 'is_new': True,
        'rating': 4.7, 'reviews_count': 43,
        'image_url': 'https://images.unsplash.com/photo-1591088398332-8a7791972843?w=500&auto=format&fit=crop',
        'description': 'Lightweight, compact stroller weighing just 5.5kg. One-hand fold, reversible seat, UV50+ canopy. Suitable from 6 months.',
        'specifications': {'Weight': '5.5 kg', 'Fold': 'One-hand compact', 'Canopy': 'UPF 50+', 'Age': '6 months - 3 years'},
    },
    {
        'name': 'Ergonomic Baby Carrier',
        'category': 'Gear',
        'price': 3499, 'original_price': 4499, 'discount_percent': 22,
        'stock': 22, 'is_featured': True,
        'rating': 4.8, 'reviews_count': 167,
        'image_url': 'https://images.unsplash.com/photo-1476703993599-0035a21b17a9?w=500&auto=format&fit=crop',
        'description': 'Hip-healthy ergonomic carrier approved by IHDI. 4 carry positions. Suitable from newborn to 3 years.',
        'specifications': {'Positions': '4', 'Approved': 'IHDI certified', 'Age': 'Newborn - 3 years', 'Max Weight': '20 kg'},
    },

    # ─── Safety ────────────────────────────────────────────────
    {
        'name': 'Baby Monitor with Camera',
        'category': 'Safety',
        'price': 4999, 'original_price': 6499, 'discount_percent': 23,
        'stock': 12, 'is_featured': True, 'is_new': True,
        'rating': 4.6, 'reviews_count': 89,
        'image_url': 'https://images.unsplash.com/photo-1609220136736-443140cffec6?w=500&auto=format&fit=crop',
        'description': '1080p HD baby monitor with night vision, two-way audio, temperature sensor, and lullabies. 300m range.',
        'specifications': {'Resolution': '1080p HD', 'Night Vision': 'Infrared', 'Range': '300 meters', 'Battery': '12 hours'},
    },

    # ─── Newborn ───────────────────────────────────────────────
    {
        'name': 'Newborn Starter Kit',
        'category': 'Newborn',
        'price': 2499, 'original_price': 3499, 'discount_percent': 29,
        'stock': 30, 'is_featured': True, 'is_new': True,
        'rating': 4.9, 'reviews_count': 156,
        'image_url': 'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=500&auto=format&fit=crop',
        'description': 'Complete newborn starter kit with 15 essential items. Includes clothing, bath items, skincare, and feeding essentials.',
        'specifications': {'Items': '15 pieces', 'Age': 'Newborn 0-3 months', 'Gift': 'Comes in gift box'},
    },
    {
        'name': 'Hospital Grade Nail File Set',
        'category': 'Newborn',
        'price': 199,
        'stock': 300,
        'rating': 4.7, 'reviews_count': 189,
        'image_url': 'https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?w=500&auto=format&fit=crop',
        'description': 'Ultra-fine nail files safe for newborn nails. Glass file, sterilizable and washable.',
        'specifications': {'Material': 'Tempered glass', 'Pack': '2 files', 'Grit': 'Ultra fine', 'Washable': 'Yes'},
    },
]

created_count = 0
updated_count = 0

for p_data in products_data:
    image_url = p_data.pop('image_url', '')
    product, created = Product.objects.get_or_create(
        name=p_data['name'],
        defaults={**p_data, 'image_url': image_url}
    )
    if not created and not product.image_url:
        # Update image_url if it was missing
        product.image_url = image_url
        product.save()
        updated_count += 1
        print(f"  🖼  Updated image: {product.name}")
    elif created:
        created_count += 1
        print(f"  ✅ Created: {product.name}")
    else:
        print(f"  ⏭  Exists: {product.name}")

print(f"\n✨ Done!")
print(f"   Created : {created_count} products")
print(f"   Updated : {updated_count} image URLs")
print(f"\n🔑 Next steps:")
print(f"   python manage.py createsuperuser   ← create admin")
print(f"   python manage.py runserver          ← start server")
print(f"   Admin: http://localhost:8000/admin/ ← manage products")
