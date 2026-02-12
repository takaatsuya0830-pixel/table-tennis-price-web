from django.db import models
import json

class Product(models.Model):
    category_choices = (
        (1, 'Rubber'),
        (2, 'Racket'),
        (3, 'Shoes'),
        (4, 'Apparel'),
        (5, 'Other'),
    )
    product_name = models.CharField(max_length=200)
    # search_keywords will store a JSON list of strings, e.g. ["tenergy 05", "05800"]
    search_keywords = models.TextField(default='[]', help_text="JSON list of search keywords")
    category_id = models.IntegerField(choices=category_choices, default=5)

    def set_keywords(self, keywords_list):
        self.search_keywords = json.dumps(keywords_list, ensure_ascii=False)

    def get_keywords(self):
        try:
            return json.loads(self.search_keywords)
        except json.JSONDecodeError:
            return []

    def __str__(self):
        return self.product_name

class CrawledItem(models.Model):
    shop_id = models.CharField(max_length=50) # e.g. 'amazon', 'rakuten', 'jasupo'
    raw_title = models.CharField(max_length=500)
    price = models.IntegerField()
    url = models.URLField(max_length=1000)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True, related_name='crawled_items')
    last_updated = models.DateTimeField(auto_now=True)
    in_stock = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.shop_id}: {self.raw_title} ({self.price} JPY)"
