from django.core.management.base import BaseCommand
from core.models import Product

class Command(BaseCommand):
    help = 'Seeds the database with initial product data'

    def handle(self, *args, **options):
        products = [
            {"name": "Tenergy 05", "keywords": ["tenergy 05", "05800", "テナジー05"], "cat": 1},
            {"name": "Tenergy 64", "keywords": ["tenergy 64", "05820", "テナジー64"], "cat": 1},
            {"name": "Dignics 05", "keywords": ["dignics 05", "06040", "ディグニクス05"], "cat": 1},
            {"name": "Dignics 09C", "keywords": ["dignics 09c", "06070", "ディグニクス09C"], "cat": 1},
            {"name": "Fastarc G-1", "keywords": ["fastarc g-1", "NR-8702", "ファスタークG-1"], "cat": 1},
             {"name": "Viscaria", "keywords": ["viscaria", "30041", "ビスカリア"], "cat": 2},
        ]

        for p_data in products:
            p, created = Product.objects.get_or_create(product_name=p_data["name"], category_id=p_data["cat"])
            p.set_keywords(p_data["keywords"])
            p.save()
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created product: {p.product_name}'))
            else:
                self.stdout.write(f'Product already exists: {p.product_name}')
