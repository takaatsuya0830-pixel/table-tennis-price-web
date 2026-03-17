from django.shortcuts import render
from core.models import Product
from django.db.models import Q, Min

def index(request):
    # ユーザーが画面で選んだ条件を受け取る
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    sort = request.GET.get('sort', '')
    
    # ベースとして、まずは全商品を取得する準備
    products = Product.objects.all()
    
    # 1. キーワード検索が入力されていたら絞り込む
    if query:
        products = products.filter(
            Q(product_name__icontains=query) | Q(search_keywords__icontains=query)
        )
        
    # 2. カテゴリが選ばれていたら絞り込む (1: Rubber, 2: Racket)
    if category:
        products = products.filter(category_id=category)
        
    # 3. 各商品の「最安値」を計算してデータにくっつける（アノテーション）
    products = products.annotate(min_price=Min('crawled_items__price'))
    
    # 4. 「安い順」が選ばれていたら、今計算した min_price で並び替える
    if sort == 'cheap':
        products = products.order_by('min_price')
        
    # 画面表示を高速化するためのおまじない
    products = products.prefetch_related('crawled_items')

    context = {
        'products': products,
        'query': query,
        'category': category,
        'sort': sort,
    }
    return render(request, 'web/index.html', context)
