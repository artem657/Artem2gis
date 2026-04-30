import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from dashboard.models import Review, InstagramPost, Improvement
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Seed database with sample ITK and KAZGASA review data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@itk.kz', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser created: admin / admin123'))

        Review.objects.all().delete()
        InstagramPost.objects.all().delete()
        Improvement.objects.all().delete()

        # --- ITK Reviews ---
        itk_reviews_data = [
            # Positive - Teachers
            ('2gis', 'Арман К.', 'Преподаватели — лучшее в этом колледже! Назгуль Сарсембековна объясняет очень доступно, всегда готова помочь.', 5, 'positive', 'teachers'),
            ('2gis', 'Айгерим Б.', 'Райкуль Кайнарбайкызы — прекрасный преподаватель казахского языка, патриот и профессионал.', 5, 'positive', 'teachers'),
            ('2gis', 'Данияр С.', 'Арайлым Жумагалиевна — глубокое знание предмета, строгая но справедливая.', 5, 'positive', 'teachers'),
            ('google', 'Мадина Р.', 'Преподавательский состав на высоком уровне. Видно что люди любят своё дело.', 5, 'positive', 'teachers'),
            ('google', 'Асхат Н.', 'Хорошие преподаватели, без коррупции — взятки исключены. Редкость для нашего времени!', 5, 'positive', 'teachers'),
            ('instagram', 'itk_student_2023', 'Наши преподы — топ! 🔥 #ИТК #Алматы', 5, 'positive', 'teachers'),
            ('instagram', 'almat_dev', 'Лучший колледж для IT в Алматы! Учителя реально помогают расти 💻', 5, 'positive', 'education'),
            ('forum', 'prog_almaty', 'Поступил в ИТК — не пожалел. Цена обучения намного ниже чем в других колледжах при хорошем качестве.', 4, 'positive', 'price'),
            # Positive - Education
            ('2gis', 'Серик А.', 'Хорошая база для IT-специальностей, лаборатории оснащены нормально.', 4, 'positive', 'education'),
            ('2gis', 'Зарина М.', 'Студенческая жизнь активная — праздники, конкурсы, всегда что-то происходит.', 4, 'positive', 'atmosphere'),
            ('google', 'Нурлан Б.', 'Доступная цена + хорошие преподаватели = отличный выбор для IT.', 4, 'positive', 'price'),
            ('google', 'Камила Е.', 'Приятная атмосфера внутри, коллектив дружный, студенты помогают друг другу.', 4, 'positive', 'atmosphere'),
            ('instagram', 'kz_coder', 'Конкурс эссе выиграл в ИТК! Горжусь! 🏆 #ИТК #Алматы', 4, 'positive', 'atmosphere'),
            ('forum', 'student_itk22', 'Чисто внутри помещений, IT-лаборатории есть всё необходимое.', 4, 'positive', 'infrastructure'),
            # Neutral
            ('2gis', 'Акбар Д.', 'Нормальный колледж. Есть плюсы и минусы как везде.', 3, 'neutral', 'other'),
            ('google', 'Айдана К.', 'Расположение удобное, рядом с остановками. Здание немного старое снаружи.', 3, 'neutral', 'infrastructure'),
            ('2gis', 'Тимур Ж.', 'Среднее образование, но цена оправдана.', 3, 'neutral', 'education'),
            # Negative - Infrastructure
            ('2gis', 'Рустем О.', 'Здание тесноватое для количества студентов. Зимой в некоторых кабинетах прохладно.', 2, 'negative', 'infrastructure'),
            ('2gis', 'Алия Б.', 'Столовой нормальной нет — приходится выходить в соседние кафе. Неудобно.', 2, 'negative', 'infrastructure'),
            ('google', 'Берик С.', 'Старые окна в некоторых кабинетах, сквозняки зимой.', 2, 'negative', 'infrastructure'),
            ('forum', 'anon_2023', 'Здание снаружи выглядит плохо, ремонт нужен. Внутри получше.', 2, 'negative', 'infrastructure'),
            # Suspicious (nakrutka)
            ('2gis', 'user1234', 'Лучший колледж в мире!!!', 5, 'positive', 'other'),
            ('2gis', 'user1235', 'Все супер, советую всем!', 5, 'positive', 'other'),
            ('2gis', 'user1236', 'Топ колледж!', 5, 'positive', 'other'),
            # Negative emotional
            ('forum', 'ex_student_angry', 'Все учителя ужасные, ничему не учат! Жалею что поступил.', 1, 'negative', 'teachers'),
            ('google', 'razocharan22', 'Не рекомендую, потраченное время впустую.', 1, 'negative', 'education'),
        ]

        start_date = date(2022, 1, 1)
        suspicious_authors = {'user1234', 'user1235', 'user1236'}

        for i, (source, author, text, rating, sentiment, category) in enumerate(itk_reviews_data):
            d = start_date + timedelta(days=random.randint(0, 800))
            Review.objects.create(
                college='itk', source=source, author=author, text=text,
                rating=rating, sentiment=sentiment, category=category,
                date=d, is_suspicious=(author in suspicious_authors),
                likes=random.randint(0, 50),
            )

        # --- KAZGASA Reviews ---
        kazgasa_data = [
            ('2gis', 'Ботагоз А.', 'Огромная территория, отдельные мастерские по профилям — архитектура, дизайн. Впечатляет.', 4, 'positive', 'infrastructure'),
            ('2gis', 'Ернар С.', 'Статусный колледж, хорошая репутация у работодателей.', 4, 'positive', 'education'),
            ('google', 'Диана М.', 'Творческая атмосфера, масштабные посвящения, события.', 4, 'positive', 'atmosphere'),
            ('2gis', 'Нурсултан Ж.', 'Лифты постоянно ломаются, огромные очереди в столовой.', 2, 'negative', 'infrastructure'),
            ('2gis', 'Гульнур К.', 'Преподаватели требовательные, высокая конкуренция среди студентов.', 3, 'neutral', 'teachers'),
            ('google', 'Дамир Б.', 'Старые парты в некоторых аудиториях, душно летом.', 2, 'negative', 'infrastructure'),
            ('forum', 'kazgasa_student', 'Хорошее место для дизайнеров и архитекторов, но не для всех.', 3, 'neutral', 'education'),
            ('2gis', 'Айнур О.', 'Очень большой кампус, иногда теряешься. Масштабно.', 3, 'neutral', 'infrastructure'),
            ('google', 'Темир А.', 'Уважаемый колледж, но административные процессы медленные.', 3, 'neutral', 'other'),
            ('2gis', 'Саулет К.', 'Старая мебель ломается постоянно. Вкладывайте в ремонт!', 2, 'negative', 'infrastructure'),
        ]

        for source, author, text, rating, sentiment, category in kazgasa_data:
            d = start_date + timedelta(days=random.randint(0, 800))
            Review.objects.create(
                college='kazgasa', source=source, author=author, text=text,
                rating=rating, sentiment=sentiment, category=category,
                date=d, likes=random.randint(0, 30),
            )

        # --- Instagram Posts ---
        ig_captions = [
            ('🎓 День открытых дверей в ИТК! Приходите узнать больше о наших IT-специальностях. #ИТК #Алматы #IT', 342, 45, True),
            ('💻 Наши студенты победили на городском хакатоне! Гордимся! #ИТК #Хакатон #Победа', 287, 63, True),
            ('🏆 Конкурс эссе — итоги! Поздравляем победителей! #ИТК #Конкурс', 198, 34, False),
            ('📚 Начало нового учебного года! Добро пожаловать, первокурсники! #ИТК #2024', 412, 87, True),
            ('🎉 День студента в ИТК — праздник, игры, музыка! #ДеньСтудента #ИТК', 365, 72, True),
            ('💡 Открылась новая IT-лаборатория! Современное оборудование для наших студентов. #ИТК #Новое', 256, 41, False),
            ('🌟 Наш выпускник устроился в крупную IT-компанию! #ИТК #Успех #Выпускник', 178, 29, False),
            ('🎨 Творческий конкурс среди студентов ИТК. Таланты! #ИТК #Творчество', 145, 22, False),
        ]

        base_ig = date(2023, 6, 1)
        for i, (cap, likes, comments, popular) in enumerate(ig_captions):
            d = base_ig + timedelta(days=i * 30 + random.randint(0, 15))
            er = round((likes + comments) / 1200 * 100, 2)
            InstagramPost.objects.create(
                college='itk', caption=cap, likes=likes, comments=comments,
                date=d, is_popular=popular, engagement_rate=er,
                post_url=f'https://instagram.com/p/itk_post_{i}/'
            )

        # --- Improvements ---
        improvements = [
            ('2gis', 'Ответить на все негативные отзывы', 'Написать официальные ответы на отрицательные отзывы в 2GIS, объяснить ситуацию и показать что проблемы решаются.', 'high'),
            ('2gis', 'Попросить студентов оставлять отзывы', 'Организовать кампанию среди довольных студентов для увеличения количества отзывов на 2GIS.', 'high'),
            ('2gis', 'Обновить фотографии', 'Добавить свежие фото интерьера, лабораторий, мероприятий. Старые фото отпугивают абитуриентов.', 'medium'),
            ('2gis', 'Указать актуальное расписание', 'Обновить время работы и актуальные контакты в 2GIS профиле.', 'medium'),
            ('2gis', 'Фильтрация накрученных отзывов', 'Настроить мониторинг и помечать подозрительные однотипные отзывы для модерации.', 'low'),
            ('instagram', 'Публиковать контент регулярно', 'Установить график публикаций: минимум 3 поста в неделю для удержания аудитории.', 'high'),
            ('instagram', 'Добавить Stories с жизнью колледжа', 'Показывать закулисье — подготовку мероприятий, преподавателей, достижения студентов.', 'high'),
            ('instagram', 'Reels с IT-контентом', 'Короткие видео о профессиях, карьере выпускников, учебном процессе привлекут абитуриентов.', 'high'),
            ('instagram', 'Хэштег стратегия', 'Использовать релевантные хэштеги: #ITколледж #АлматыIT #ИТобразование для охвата.', 'medium'),
            ('instagram', 'Коллаборации с выпускниками', 'Публикации историй успеха выпускников — лучшее социальное доказательство для абитуриентов.', 'medium'),
            ('instagram', 'UGC-контент', 'Поощрять студентов отмечать колледж в своих постах — репостить лучший UGC контент.', 'low'),
        ]

        for platform, title, desc, priority in improvements:
            Improvement.objects.create(
                platform=platform, title=title, description=desc, priority=priority
            )

        self.stdout.write(self.style.SUCCESS(f'Done! Created reviews, posts and improvements.'))
