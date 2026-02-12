from django.contrib import admin
from .models import Product, CrawledItem

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'category_id')
    search_fields = ('product_name',)

@admin.register(CrawledItem)
class CrawledItemAdmin(admin.ModelAdmin):
    list_display = ('raw_title', 'price', 'shop_id', 'product', 'in_stock')
    list_filter = ('shop_id', 'in_stock')
    search_fields = ('raw_title',)
