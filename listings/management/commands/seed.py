from django.core.management.base import BaseCommand
from listings.models import Product
from django.utils import timezone
from decimal import Decimal
import random

SAMPLE_DATA = [
    {
        "title": "iPhone 12 128GB - Excellent Condition",
        "price": Decimal("32999.00"),
        "location": "South Delhi",
        "condition": "Like New",
        "category": "Mobiles",
        "image_url": "https://picsum.photos/seed/iphone12/600/600",
    },
    {
        "title": "Honda Activa 5G 2019 Model",
        "price": Decimal("42000.00"),
        "location": "Noida",
        "condition": "Used",
        "category": "Bikes",
        "image_url": "https://picsum.photos/seed/activa/600/600",
    },
    {
        "title": "Wooden Study Table with Drawer",
        "price": Decimal("2499.00"),
        "location": "Gurugram",
        "condition": "Used",
        "category": "Furniture",
        "image_url": "https://picsum.photos/seed/table/600/600",
    },
    {
        "title": "Gaming PC Ryzen 5, 16GB RAM",
        "price": Decimal("39999.00"),
        "location": "Rohini",
        "condition": "Used",
        "category": "Computers",
        "image_url": "https://picsum.photos/seed/pc/600/600",
    },
    {
        "title": "Canon EOS 200D DSLR + Kit Lens",
        "price": Decimal("28999.00"),
        "location": "Dwarka",
        "condition": "Like New",
        "category": "Cameras",
        "image_url": "https://picsum.photos/seed/canon/600/600",
    },
    {
        "title": "2BHK Flat for Rent near Metro",
        "price": Decimal("18000.00"),
        "location": "Ghaziabad",
        "condition": "Used",
        "category": "Properties",
        "image_url": "https://picsum.photos/seed/flat/600/600",
    },
]

class Command(BaseCommand):
    help = "Seed the database with sample Product listings"

    def handle(self, *args, **options):
        created = 0
        for item in SAMPLE_DATA:
            obj, was_created = Product.objects.get_or_create(
                title=item["title"],
                defaults={**item, "posted_at": timezone.now()}  # ✅ FIXED HERE
            )
            if was_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {created} products."))
