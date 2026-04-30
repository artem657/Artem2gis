import json
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg, Sum, Q
from django.db.models.functions import TruncMonth
from django.http import JsonResponse
from django.shortcuts import render
from .models import Review, InstagramPost, Improvement


@login_required
def dashboard(request):
    # --- Общая статистика ИТК ---
    itk_reviews = Review.objects.filter(college='itk')
    kazgasa_reviews = Review.objects.filter(college='kazgasa')

    itk_total = itk_reviews.count()
    itk_positive = itk_reviews.filter(sentiment='positive').count()
    itk_negative = itk_reviews.filter(sentiment='negative').count()
    itk_neutral = itk_reviews.filter(sentiment='neutral').count()
    itk_avg_rating = itk_reviews.filter(rating__isnull=False).aggregate(avg=Avg('rating'))['avg'] or 0
    itk_suspicious = itk_reviews.filter(is_suspicious=True).count()

    kazgasa_total = kazgasa_reviews.count()
    kazgasa_positive = kazgasa_reviews.filter(sentiment='positive').count()
    kazgasa_negative = kazgasa_reviews.filter(sentiment='negative').count()
    kazgasa_avg_rating = kazgasa_reviews.filter(rating__isnull=False).aggregate(avg=Avg('rating'))['avg'] or 0

    # --- Тональность по источникам (ИТК) ---
    sources = ['2gis', 'instagram', 'google', 'forum']
    source_labels = ['2GIS', 'Instagram', 'Google Maps', 'Форум']
    source_positive = []
    source_negative = []
    source_neutral = []
    for s in sources:
        source_positive.append(itk_reviews.filter(source=s, sentiment='positive').count())
        source_negative.append(itk_reviews.filter(source=s, sentiment='negative').count())
        source_neutral.append(itk_reviews.filter(source=s, sentiment='neutral').count())

    # --- Оценки по категориям ---
    categories = ['infrastructure', 'teachers', 'education', 'price', 'atmosphere']
    cat_labels = ['Инфраструктура', 'Преподаватели', 'Образование', 'Стоимость', 'Атмосфера']
    cat_avg = []
    for c in categories:
        avg = itk_reviews.filter(category=c, rating__isnull=False).aggregate(avg=Avg('rating'))['avg']
        cat_avg.append(round(avg, 2) if avg else 0)

    # --- Сравнение ИТК vs КАЗГАСА по категориям ---
    compare_itk = []
    compare_kazgasa = []
    for c in categories:
        avg_itk = itk_reviews.filter(category=c, rating__isnull=False).aggregate(avg=Avg('rating'))['avg']
        avg_kaz = kazgasa_reviews.filter(category=c, rating__isnull=False).aggregate(avg=Avg('rating'))['avg']
        compare_itk.append(round(avg_itk, 2) if avg_itk else 0)
        compare_kazgasa.append(round(avg_kaz, 2) if avg_kaz else 0)

    # --- Instagram ИТК ---
    itk_posts = InstagramPost.objects.filter(college='itk').order_by('-likes')[:5]
    total_ig_likes = InstagramPost.objects.filter(college='itk').aggregate(s=Count('likes'))['s'] or 0
    popular_posts = InstagramPost.objects.filter(college='itk', is_popular=True)

    # --- Instagram по месяцам ---
    ig_monthly = (
        InstagramPost.objects.filter(college='itk')
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(post_count=Count('id'), total_likes=Sum('likes'))
        .order_by('month')[:6]
    )
    ig_months = [r['month'].strftime('%Y-%m') if r['month'] else '' for r in ig_monthly]
    ig_likes = [r['total_likes'] or 0 for r in ig_monthly]

    # --- Improvements ---
    improvements_2gis = Improvement.objects.filter(platform='2gis').order_by('priority')
    improvements_ig = Improvement.objects.filter(platform='instagram').order_by('priority')

    # --- Последние отзывы ---
    recent_reviews = itk_reviews.order_by('-date')[:10]

    # Radar chart: overall comparison
    radar_labels = cat_labels
    radar_itk = compare_itk
    radar_kazgasa = compare_kazgasa

    context = {
        # Stats
        'itk_total': itk_total,
        'itk_positive': itk_positive,
        'itk_negative': itk_negative,
        'itk_neutral': itk_neutral,
        'itk_avg_rating': round(itk_avg_rating, 1),
        'itk_suspicious': itk_suspicious,
        'kazgasa_total': kazgasa_total,
        'kazgasa_positive': kazgasa_positive,
        'kazgasa_negative': kazgasa_negative,
        'kazgasa_avg_rating': round(kazgasa_avg_rating, 1),
        # Charts JSON
        'source_labels': json.dumps(source_labels, ensure_ascii=False),
        'source_positive': json.dumps(source_positive),
        'source_negative': json.dumps(source_negative),
        'source_neutral': json.dumps(source_neutral),
        'cat_labels': json.dumps(cat_labels, ensure_ascii=False),
        'cat_avg': json.dumps(cat_avg),
        'radar_labels': json.dumps(radar_labels, ensure_ascii=False),
        'radar_itk': json.dumps(radar_itk),
        'radar_kazgasa': json.dumps(radar_kazgasa),
        'ig_months': json.dumps(ig_months, ensure_ascii=False),
        'ig_likes': json.dumps(ig_likes),
        # Lists
        'itk_posts': itk_posts,
        'popular_posts': popular_posts,
        'improvements_2gis': improvements_2gis,
        'improvements_ig': improvements_ig,
        'recent_reviews': recent_reviews,
    }
    return render(request, 'dashboard/dashboard.html', context)


@login_required
def reviews_api(request):
    sentiment = request.GET.get('sentiment', '')
    source = request.GET.get('source', '')
    college = request.GET.get('college', 'itk')
    qs = Review.objects.filter(college=college)
    if sentiment:
        qs = qs.filter(sentiment=sentiment)
    if source:
        qs = qs.filter(source=source)
    data = list(qs.values('author', 'text', 'rating', 'sentiment', 'source', 'date', 'category')[:20])
    return JsonResponse({'reviews': data})
