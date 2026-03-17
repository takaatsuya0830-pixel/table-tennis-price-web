from django.core.management.base import BaseCommand
from core.models import Product, CrawledItem  # pyright: ignore[reportImplicitRelativeImport]
from core.scraper import MockScraper, KokusaiScraper, takutuuScraper
from core.normalizer import Normalizer

class Command(BaseCommand):
    help = 'Runs the crawler and normalizer'

    def handle(self, *args, **options):
        self.stdout.write("Starting crawl...")
        
        # 1. Scrape
        scrapers = [MockScraper('amazon'), MockScraper('jasupo'), KokusaiScraper(), takutuuScraper()]
        all_items = []
        for scraper in scrapers:
            items = scraper.crawl()
            all_items.extend(items)
            self.stdout.write(f"Scraped {len(items)} items from {scraper.shop_name}")

        # 2. Normalize and Save
        normalizer = Normalizer()
        products = list(Product.objects.all())
        
        count = 0
        for item_data in all_items:
            # 1. First, normalize (Name Aggregation)
            matched_product = normalizer.normalize(item_data['raw_title'], products)
            
            # 2. Use update_or_create for UPSERT (Update if exists, Create if not)
            # Look for data matching shop_id and url, scrape defaults with new data
            crawled_item, created = CrawledItem.objects.update_or_create(
                shop_id=item_data['shop_id'],
                url=item_data['url'],
                defaults={
                    'raw_title': item_data['raw_title'],
                    'price': item_data['price'],
                    'in_stock': item_data['in_stock'],
                    'product': matched_product
                }
            )
            
            if matched_product:
                # Change message based on 'created' status
                status = "New" if created else "Updated"
                self.stdout.write(self.style.SUCCESS(f"Matched ({status}): {item_data['raw_title']} -> {matched_product.product_name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Unmatched: {item_data['raw_title']}"))
            
            count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully processed {count} items'))
