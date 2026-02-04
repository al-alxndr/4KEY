import sys
import getpass

from app import create_app, db
from app.models import User


def main():
    app = create_app()

    with app.app_context():
        username = input("Username админа: ").strip()
        email = input("Email админа: ").strip().lower()

        if not username or not email:
            print("Ошибка: username и email обязательны.")
            sys.exit(1)

        user = User.query.filter((User.username == username) | (User.email == email)).first()

        if user:
            user.is_admin = True
            db.session.commit()
            print(f"OK – пользователь '{user.username}' обновлён: is_admin=True")
            return

        password = getpass.getpass("Пароль админа (ввод скрыт): ").strip()
        password2 = getpass.getpass("Повтор пароля: ").strip()

        if len(password) < 6:
            print("Ошибка: пароль должен быть не короче 6 символов.")
            sys.exit(1)
        if password != password2:
            print("Ошибка: пароли не совпадают.")
            sys.exit(1)

        new_user = User(username=username, email=email, is_admin=True)
        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()
        print(f"OK – администратор создан: '{new_user.username}' (is_admin=True)")


if __name__ == "__main__":
    main()