from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Review',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('source', models.CharField(choices=[('2gis', '2GIS'), ('instagram', 'Instagram'), ('google', 'Google Maps'), ('forum', 'Форум')], max_length=20, verbose_name='Источник')),
                ('college', models.CharField(choices=[('itk', 'ИТК'), ('kazgasa', 'КАЗГАСА')], default='itk', max_length=20, verbose_name='Колледж')),
                ('author', models.CharField(max_length=200, verbose_name='Автор')),
                ('text', models.TextField(verbose_name='Текст отзыва')),
                ('rating', models.IntegerField(blank=True, null=True, verbose_name='Оценка (1-5)')),
                ('sentiment', models.CharField(choices=[('positive', 'Позитивный'), ('negative', 'Негативный'), ('neutral', 'Нейтральный')], max_length=20, verbose_name='Тональность')),
                ('category', models.CharField(choices=[('infrastructure', 'Инфраструктура'), ('teachers', 'Преподаватели'), ('education', 'Образование'), ('price', 'Стоимость'), ('atmosphere', 'Атмосфера'), ('other', 'Другое')], default='other', max_length=30, verbose_name='Категория')),
                ('date', models.DateField(verbose_name='Дата')),
                ('is_suspicious', models.BooleanField(default=False, verbose_name='Подозрительный')),
                ('likes', models.IntegerField(default=0, verbose_name='Лайки')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'Отзыв', 'verbose_name_plural': 'Отзывы', 'ordering': ['-date']},
        ),
        migrations.CreateModel(
            name='InstagramPost',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('college', models.CharField(choices=[('itk', 'ИТК'), ('kazgasa', 'КАЗГАСА')], default='itk', max_length=20, verbose_name='Колледж')),
                ('post_url', models.URLField(blank=True, verbose_name='Ссылка на пост')),
                ('caption', models.TextField(verbose_name='Подпись')),
                ('likes', models.IntegerField(default=0, verbose_name='Лайки')),
                ('comments', models.IntegerField(default=0, verbose_name='Комментарии')),
                ('date', models.DateField(verbose_name='Дата публикации')),
                ('is_popular', models.BooleanField(default=False, verbose_name='Популярная публикация')),
                ('engagement_rate', models.FloatField(default=0.0, verbose_name='Вовлечённость %')),
            ],
            options={'verbose_name': 'Публикация Instagram', 'verbose_name_plural': 'Публикации Instagram', 'ordering': ['-date']},
        ),
        migrations.CreateModel(
            name='Improvement',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('platform', models.CharField(choices=[('instagram', 'Instagram'), ('2gis', '2GIS'), ('general', 'Общее')], max_length=20, verbose_name='Платформа')),
                ('title', models.CharField(max_length=300, verbose_name='Заголовок')),
                ('description', models.TextField(verbose_name='Описание')),
                ('priority', models.CharField(choices=[('high', 'Высокий'), ('medium', 'Средний'), ('low', 'Низкий')], default='medium', max_length=10, verbose_name='Приоритет')),
                ('is_done', models.BooleanField(default=False, verbose_name='Выполнено')),
            ],
            options={'verbose_name': 'Рекомендация', 'verbose_name_plural': 'Рекомендации'},
        ),
    ]
