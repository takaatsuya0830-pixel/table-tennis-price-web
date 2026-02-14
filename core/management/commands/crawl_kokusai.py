from django.core.management.base import BaseCommand
import requests
from bs4 import BeautifulSoup
import re
import time

class KokusaiCrawler:
    """
    Crawler class for Kokusai Takkyu (International Table Tennis)
    Designed to be extensible for future text mining.
    """
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    }

    def fetch_page(self, url):
        """
        Fetches the HTML content of the page.
        """
        print(f"Accessing: {url}")
        time.sleep(2)  # サーバー負荷軽減のための待機 (Requirement 4)
        
        try:
            response = requests.get(url, headers=self.HEADERS, timeout=10)
            response.encoding = response.apparent_encoding  # 文字化け防止
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Error fetching page: {e}")
            return None

    def parse_product_data(self, html):
        """
        Parses HTML and returns a dictionary of product data.
        """
        soup = BeautifulSoup(html, 'html.parser')
        data = {
            'product_name': None,
            'price': None,
            'raw_text_data': []
        }

        # --- CSS Selectors (Requirement 6) ---
        # Modify these selectors if the site structure changes.
        # Use Chrome DevTools (Right click -> Inspect) to find the correct selector.
        
        # 1. Product Name Selector
        # Example: <div class="name">Tenergy 05</div>
        NAME_SELECTOR = '#content > div.inner_content > form:nth-child(4) > div.box-brandname' # 仮のセレクタ (要確認)

        # 2. Price Selector
        # Example: <div class="price">販売価格: ￥8,360 (税込)</div>
        # Commonly found classes: .price, .sale_price, .detail_price_box
        PRICE_SELECTOR = '#content > div.inner_content > form:nth-child(4) > div.info > div.info-right > table:nth-child(1) > tbody > tr:nth-child(3) > td > font' # 仮のセレクタ (要確認)

        # -------------------------------------

        # Extract Name
        name_tag = soup.select_one(NAME_SELECTOR)
        if name_tag:
            data['product_name'] = name_tag.get_text(strip=True)

        # Extract Price (Requirement 3)
        price_tag = soup.select_one(PRICE_SELECTOR)
        if price_tag:
            raw_price_text = price_tag.get_text(strip=True)
            print(f"Found raw price text: {raw_price_text}")
            
            # Remove comma, yen symbol, and other non-digit characters
            # Finds the first sequence of digits
            match = re.search(r'[\d,]+', raw_price_text)
            if match:
                clean_num = match.group().replace(',', '')
                data['price'] = int(clean_num)

        # Extract Raw Text for Future Analysis (Requirement 5)
        # Gets all text from the main description area
        desc_selector = 'div.item_comment' # 仮のセレクタ
        desc_tag = soup.select_one(desc_selector)
        if desc_tag:
            data['raw_text_data'].append(desc_tag.get_text(strip=True))

        return data

class Command(BaseCommand):
    help = 'Crawls a specific product page from Kokusai Takkyu'

    def handle(self, *args, **options):
        # Test URL (Requirement 2)
        # Please update this URL to a valid product page if it returns 404.
        TARGET_URL = "https://www.kokusaitakkyu.com/shopdetail/007001000003/" # Example: Dignics 09C

        crawler = KokusaiCrawler()
        html = crawler.fetch_page(TARGET_URL)
        
        if html:
            product_data = crawler.parse_product_data(html)
            
            self.stdout.write("--------------------------------------------------")
            self.stdout.write(f"Product Name: {product_data['product_name']}")
            self.stdout.write(f"Price       : {product_data['price']}")
            self.stdout.write(f"Raw Data Len: {len(str(product_data['raw_text_data']))}")
            self.stdout.write("--------------------------------------------------")
            
            if product_data['price']:
                self.stdout.write(self.style.SUCCESS("Successfully extracted price!"))
            else:
                self.stdout.write(self.style.WARNING("Failed to extract price. Please check CSS selectors."))
