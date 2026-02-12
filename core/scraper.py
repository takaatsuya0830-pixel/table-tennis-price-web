import random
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
