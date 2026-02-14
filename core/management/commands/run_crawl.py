from django.core.management.base import BaseCommand
from core.models import Product, CrawledItem  # pyright: ignore[reportImplicitRelativeImport]
from core.scraper import MockScraper, KokusaiScraper
from core.normalizer import Normalizer

class Command(BaseCommand):
    help = 'Runs the crawler and normalizer'

    def handle(self, *args, **options):
        self.stdout.write("Starting crawl...")
        
        # 1. Scrape
        scrapers = [MockScraper('amazon'), MockScraper('jasupo'), KokusaiScraper()]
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
            # Check if item exists to avoid duplicates (simplified logic)
            # In production, check by URL + last updated
            
            crawled_item = CrawledItem(
                shop_id=item_data['shop_id'],
                raw_title=item_data['raw_title'],
                price=item_data['price'],
                url=item_data['url'],
                in_stock=item_data['in_stock']
            )
            
            matched_product = normalizer.normalize(item_data['raw_title'], products)
            if matched_product:
                crawled_item.product = matched_product
                self.stdout.write(self.style.SUCCESS(f"Matched: {item_data['raw_title']} -> {matched_product.product_name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Unmatched: {item_data['raw_title']}"))
            
            crawled_item.save()
            count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully processed {count} items'))
