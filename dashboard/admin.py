from django.contrib import admin
from .models import Review, InstagramPost, Improvement


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['college', 'source', 'author', 'rating', 'sentiment', 'category', 'date', 'is_suspicious']
    list_filter = ['college', 'source', 'sentiment', 'category', 'is_suspicious']
    search_fields = ['author', 'text']
    date_hierarchy = 'date'
    list_editable = ['is_suspicious']


@admin.register(InstagramPost)
class InstagramPostAdmin(admin.ModelAdmin):
    list_display = ['college', 'date', 'likes', 'comments', 'engagement_rate', 'is_popular']
    list_filter = ['college', 'is_popular']
    date_hierarchy = 'date'


@admin.register(Improvement)
class ImprovementAdmin(admin.ModelAdmin):
    list_display = ['platform', 'title', 'priority', 'is_done']
    list_filter = ['platform', 'priority', 'is_done']
    list_editable = ['is_done']
