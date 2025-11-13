from django.core.management.base import BaseCommand
from store.models import Category, Product, ProductImage
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Seed database with categories and products"

    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@example.com", "adminpass")
            self.stdout.write("Created superuser 'admin' with password 'adminpass'")

        cats = ["Men", "Women", "Sneakers", "Anime Figures"]
        for c in cats:
            cat, created = Category.objects.get_or_create(name=c)
            if created:
                self.stdout.write(f"Created category {c}")

        # Create simple sample products
        for i in range(1, 9):
            cat = Category.objects.order_by("?").first()
            p, created = Product.objects.get_or_create(
                title=f"Sample Product {i}",
                defaults={
                    "category": cat,
                    "description": "Demo description for sample product.",
                    "price": 499 + i * 10,
                    "stock": 10 + i,
                    "featured": True if i <= 5 else False,
                },
            )
            if created:
                self.stdout.write(f"Created product {p.title}")

        self.stdout.write("Seeding complete.")
