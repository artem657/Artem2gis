from django.db import models


class Review(models.Model):
    SOURCE_CHOICES = [
        ('2gis', '2GIS'),
        ('instagram', 'Instagram'),
        ('google', 'Google Maps'),
        ('forum', 'Форум'),
    ]
    SENTIMENT_CHOICES = [
        ('positive', 'Позитивный'),
        ('negative', 'Негативный'),
        ('neutral', 'Нейтральный'),
    ]
    CATEGORY_CHOICES = [
        ('infrastructure', 'Инфраструктура'),
        ('teachers', 'Преподаватели'),
        ('education', 'Образование'),
        ('price', 'Стоимость'),
        ('atmosphere', 'Атмосфера'),
        ('other', 'Другое'),
    ]
    COLLEGE_CHOICES = [
        ('itk', 'ИТК'),
        ('kazgasa', 'КАЗГАСА'),
    ]

    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, verbose_name='Источник')
    college = models.CharField(max_length=20, choices=COLLEGE_CHOICES, default='itk', verbose_name='Колледж')
    author = models.CharField(max_length=200, verbose_name='Автор')
    text = models.TextField(verbose_name='Текст отзыва')
    rating = models.IntegerField(null=True, blank=True, verbose_name='Оценка (1-5)')
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES, verbose_name='Тональность')
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='other', verbose_name='Категория')
    date = models.DateField(verbose_name='Дата')
    is_suspicious = models.BooleanField(default=False, verbose_name='Подозрительный')
    likes = models.IntegerField(default=0, verbose_name='Лайки')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-date']

    def __str__(self):
        return f"{self.get_college_display()} | {self.get_source_display()} | {self.author}"


class InstagramPost(models.Model):
    COLLEGE_CHOICES = [
        ('itk', 'ИТК'),
        ('kazgasa', 'КАЗГАСА'),
    ]
    college = models.CharField(max_length=20, choices=COLLEGE_CHOICES, default='itk', verbose_name='Колледж')
    post_url = models.URLField(blank=True, verbose_name='Ссылка на пост')
    caption = models.TextField(verbose_name='Подпись')
    likes = models.IntegerField(default=0, verbose_name='Лайки')
    comments = models.IntegerField(default=0, verbose_name='Комментарии')
    date = models.DateField(verbose_name='Дата публикации')
    is_popular = models.BooleanField(default=False, verbose_name='Популярная публикация')
    engagement_rate = models.FloatField(default=0.0, verbose_name='Вовлечённость %')

    class Meta:
        verbose_name = 'Публикация Instagram'
        verbose_name_plural = 'Публикации Instagram'
        ordering = ['-date']

    def __str__(self):
        return f"{self.get_college_display()} Instagram | {self.date} | ❤️ {self.likes}"


class Improvement(models.Model):
    PLATFORM_CHOICES = [
        ('instagram', 'Instagram'),
        ('2gis', '2GIS'),
        ('general', 'Общее'),
    ]
    PRIORITY_CHOICES = [
        ('high', 'Высокий'),
        ('medium', 'Средний'),
        ('low', 'Низкий'),
    ]
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, verbose_name='Платформа')
    title = models.CharField(max_length=300, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium', verbose_name='Приоритет')
    is_done = models.BooleanField(default=False, verbose_name='Выполнено')

    class Meta:
        verbose_name = 'Рекомендация'
        verbose_name_plural = 'Рекомендации'

    def __str__(self):
        return f"[{self.get_platform_display()}] {self.title}"
