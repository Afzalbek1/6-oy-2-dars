from django.shortcuts import render

# Qattiq kod qilingan ma'lumotlar (ma'lumotlar bazasi o'rniga)
postlar = [
    {"id": 1, "title": "Birinchi xabar", "text": "Bu birinchi xabar matni. Django juda qiziqarli framework!"},
    {"id": 2, "title": "Ikkinchi xabar", "text": "Bu ikkinchi xabar matni. Python bilan dasturlash oson."},
    {"id": 3, "title": "Uchinchi xabar", "text": "Bu uchinchi xabar matni. Web dasturlashni o'rganamiz."},
]


def index(request):
    """Bosh sahifa"""
    return render(request, 'blog/index.html')


def posts_list(request):
    """Barcha postlar ro'yxati"""
    context = {
        'postlar': postlar  # Shablonga ma'lumotlarni yuborish
    }
    return render(request, 'blog/posts.html', context)


def post_detail(request, post_id):
    """Bitta post sahifasi"""
    # ID bo'yicha postni topish
    post = None
    for p in postlar:
        if p['id'] == post_id:
            post = p
            break
    
    context = {
        'post': post
    }
    return render(request, 'blog/detail.html', context)
