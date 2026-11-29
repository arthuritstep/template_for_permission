from django.http import JsonResponse
from django.db.models import Q, Avg, Max, F, DecimalField, ExpressionWrapper
from decimal import Decimal

from .models import Book


def serialize_books(queryset):
    return list(queryset.values(
        'id',
        'title',
        'author',
        'genre',
        'price',
        'year',
    ))


def books_analysis(request):

    # 1. Все книги с сортировкой
    all_books = Book.objects.all().order_by('title')

    # 2. Книги дороже 5000
    expensive_books = Book.objects.filter(price__gt=5000)

    # 3. Исключаем жанр «Фантастика»
    not_fantasy = Book.objects.exclude(genre='Фантастика')

    # 4. Поиск книги через get()
    search_title = request.GET.get('title', 'Дюна')

    try:
        found_book = Book.objects.get(title=search_title)
        found_book_data = {
            'title': found_book.title,
            'author': found_book.author,
            'genre': found_book.genre,
            'price': found_book.price,
            'year': found_book.year,
        }
    except Book.DoesNotExist:
        found_book_data = None

    # 5. first(), exists(), count()
    first_book = Book.objects.first()
    books_exist = Book.objects.exists()
    books_count = Book.objects.count()

    first_book_data = None

    if first_book:
        first_book_data = {
            'title': first_book.title,
            'author': first_book.author,
            'price': first_book.price,
        }

    # 6. Поиск по двум условиям через Q
    q_books = Book.objects.filter(
        Q(genre='Фэнтези') | Q(price__gt=5000)
    )

    # 7. Книги дороже средней цены
    average_price = Book.objects.aggregate(
        average=Avg('price')
    )['average']

    books_above_average = Book.objects.filter(
        price__gt=average_price
    ) if average_price is not None else Book.objects.none()

    # 8. Средняя и максимальная цена
    price_statistics = Book.objects.aggregate(
        average_price=Avg('price'),
        max_price=Max('price'),
    )

    # 9. Наценка 10% через annotate() и F()
    books_with_markup = Book.objects.annotate(
        price_with_markup=ExpressionWrapper(
            F('price') * Decimal('1.10'),
            output_field=DecimalField(
                max_digits=12,
                decimal_places=2
            )
        )
    ).values(
        'title',
        'price',
        'price_with_markup'
    )

    # 10. Ленивые QuerySet: query и list()
    lazy_queryset = Book.objects.filter(price__gt=4000)

    sql_query = str(lazy_queryset.query)

    # list() выполняет запрос к базе данных
    evaluated_books = list(lazy_queryset)

    evaluated_books_data = [
        {
            'title': book.title,
            'price': book.price,
        }
        for book in evaluated_books
    ]

    # Общий JSON-ответ
    data = {
        '1_all_order_by': serialize_books(all_books),

        '2_filter_expensive': serialize_books(expensive_books),

        '3_exclude_fantasy': serialize_books(not_fantasy),

        '4_get_book': found_book_data,

        '5_first_exists_count': {
            'first_book': first_book_data,
            'exists': books_exist,
            'count': books_count,
        },

        '6_Q_search': serialize_books(q_books),

        '7_books_above_average': {
            'average_price': average_price,
            'books': serialize_books(books_above_average),
        },

        '8_aggregate_statistics': price_statistics,

        '9_annotate_markup': list(books_with_markup),

        '10_lazy_loading': {
            'sql_query': sql_query,
            'evaluated_books': evaluated_books_data,
        },
    }

    return JsonResponse(data, json_dumps_params={
        'ensure_ascii': False,
        'indent': 4,
    })