import random
import requests
from bs4 import BeautifulSoup
import re
import time
from datetime import datetime

class BaseScraper:
    def crawl(self):
        raise NotImplementedError

class MockScraper(BaseScraper):
    def __init__(self, shop_name):
        self.shop_name = shop_name

    def crawl(self):
        """
        Returns a list of dictionaries:
        {
            'shop_id': self.shop_name,
            'raw_title': str,
            'price': int,
            'url': str,
            'in_stock': bool
        }
        """
        # Mock data generation based on shop
        data = []
        if self.shop_name == 'amazon':
            data = [
                {'shop_id': 'amazon', 'raw_title': 'Butterfly Tenergy 05 Red Thick', 'price': 8500, 'url': 'http://amazon.co.jp/dp/12345', 'in_stock': True},
                {'shop_id': 'amazon', 'raw_title': 'Butterfly Dignics 09C Black', 'price': 9800, 'url': 'http://amazon.co.jp/dp/67890', 'in_stock': True},
                 {'shop_id': 'amazon', 'raw_title': 'Nittaku Fastarc G-1', 'price': 5000, 'url': 'http://amazon.co.jp/dp/11111', 'in_stock': True},
            ]
        elif self.shop_name == 'jasupo':
            data = [
                {'shop_id': 'jasupo', 'raw_title': '【特価】テナジー05 (05800)', 'price': 7800, 'url': 'http://jasupo.com/item/05800', 'in_stock': True},
                {'shop_id': 'jasupo', 'raw_title': 'ディグニクス05', 'price': 9000, 'url': 'http://jasupo.com/item/d05', 'in_stock': False},
            ]
        
        return data
class KokusaiScraper(BaseScraper):
    def __init__(self):
        self.shop_name = 'kokusai'  # データベースに登録されるショップ名
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        # テスト用に、取得したい商品のURLリスト（テナジーやディグニクスなど）
        self.target_urls = [
            "https://www.kokusaitakkyu.com/shopdetail/007001000003/", # 例: ディグニクス09Cなど、先ほどテストしたURL
        ]

    def crawl(self):
        data = []
        for url in self.target_urls:
            print(f"国際卓球から価格を取得中... : {url}")
            time.sleep(2)  # サーバーに迷惑をかけないための待機
            
            try:
                response = requests.get(url, headers=self.headers, timeout=10)
                response.encoding = response.apparent_encoding
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 1. 商品名の抽出とクレンジング
                name_tag = soup.select_one('.box-brandname')
                raw_title = ""
                if name_tag:
                    raw_name = name_tag.get_text(strip=True)
                    clean_name = raw_name.replace('<前の商品', '').replace('次の商品>', '')
                    clean_name = clean_name.replace('< 前の商品', '').replace('次の商品 >', '')
                    raw_title = clean_name.strip()
                
                # 2. 価格の抽出
                price_tag = soup.select_one('.info-right table tr:nth-child(3) td font')
                price = 0
                if price_tag:
                    raw_price_text = price_tag.get_text(strip=True)
                    match = re.search(r'[\d,]+', raw_price_text)
                    if match:
                        price = int(match.group().replace(',', ''))
                
                # 3. データが取れていれば、システムに渡すリストに追加
                if raw_title and price:
                    data.append({
                        'shop_id': self.shop_name,
                        'raw_title': raw_title,
                        'price': price,
                        'url': url,
                        'in_stock': True
                    })
                    
            except Exception as e:
                print(f"エラーが発生しました ({url}): {e}")
                
        return data