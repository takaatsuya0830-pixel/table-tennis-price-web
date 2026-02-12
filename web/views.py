from django.shortcuts import render
from core.models import Product, CrawledItem
from django.db.models import Min

def index(request):
    query = request.GET.get('q')
    products = None
    
    if query:
        # Simple search implementation
        # In production, this would use the normalizer to match the query to a product
        # Here we just search by name for simplicity + basic keyword match
        from django.db.models import Q
        # Search by product name OR search_keywords
        products = Product.objects.filter(
            Q(product_name__icontains=query) | Q(search_keywords__icontains=query)
        )
        
        # Optimize: Prefetch related crawled items and sort by price
        products = products.prefetch_related('crawled_items')

    context = {
        'products': products,
        'query': query,
    }
    return render(request, 'web/index.html', context)
