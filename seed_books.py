from app import create_app, db
from app.models import Category, Author, Book

app = create_app()

FAVORITES = [
    {
        "title": "The Pragmatic Programmer",
        "year": 1999,
        "category": "Programming",
        "author": "Andrew Hunt, David Thomas",
        "desc": "Практические подходы к разработке ПО, инженерное мышление и дисциплина."
    },
    {
        "title": "Clean Code",
        "year": 2008,
        "category": "Programming",
        "author": "Robert C. Martin",
        "desc": "Принципы читаемого кода, практики, антипаттерны."
    },
    {
        "title": "1984",
        "year": 1949,
        "category": "Fiction",
        "author": "George Orwell",
        "desc": "Антиутопия о контроле, языке и свободе."
    },
    {
        "title": "Sapiens",
        "year": 2011,
        "category": "Non-fiction",
        "author": "Yuval Noah Harari",
        "desc": "История человечества, идеи и структуры общества."
    },
    {
        "title": "Dune",
        "year": 1965,
        "category": "Sci-Fi",
        "author": "Frank Herbert",
        "desc": "Эпическая научная фантастика о власти, экологии и судьбе."
    },
]

def get_or_create(model, **kwargs):
    obj = model.query.filter_by(**kwargs).first()
    if obj:
        return obj
    obj = model(**kwargs)
    db.session.add(obj)
    return obj

with app.app_context():
    db.create_all()

    for item in FAVORITES:
        cat = get_or_create(Category, name=item["category"])
        auth = get_or_create(Author, name=item["author"])

        exists = Book.query.filter_by(title=item["title"], year=item["year"]).first()
        if exists:
            continue

        b = Book(
            title=item["title"],
            year=item["year"],
            description=item["desc"],
            category=cat,
            author=auth,
            is_active=True,
            available_copies=5,
            status="available",
            purchase_price=19.99,
            rent_price_2w=4.99,
            rent_price_1m=7.99,
            rent_price_3m=12.99,
        )
        db.session.add(b)

    db.session.commit()
    print("OK – книги добавлены (seed).")