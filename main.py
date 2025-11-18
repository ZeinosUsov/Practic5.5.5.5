import json
import os

DATA_FILE = "users.json"


def load_users():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump([], file, indent=4, ensure_ascii=False)
        return []

    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_users(users):
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(users, file, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")
        return False


def display_users(users):
    if not users:
        print("Список пользователей пуст")
        return

    print("\n" + "=" * 80)
    print(f"{'ID':<4} {'Имя':<20} {'Email':<25} {'Город':<15} {'Статус':<10}")
    print("-" * 80)

    for user in users:
        print(f"{user['id']:<4} {user['name']:<20} {user['email']:<25} {user['city']:<15} {user['status']:<10}")

    print("=" * 80)


def add_user(users):
    print("\n--- Добавление нового пользователя ---")

    name = input("Введите имя: ").strip()
    if not name:
        print("Ошибка: Имя не может быть пустым")
        return users

    email = input("Введите email: ").strip()
    if not email:
        print("Ошибка: Email не может быть пустым")
        return users

    # Проверка уникальности email
    for user in users:
        if user['email'].lower() == email.lower():
            print("Ошибка: Пользователь с таким email уже существует")
            return users

    city = input("Введите город: ").strip()
    if not city:
        print("Ошибка: Город не может быть пустым")
        return users

    # Улучшенный выбор статуса через меню 1/2
    print("\nВыберите статус:")
    print("1 - Active (активный)")
    print("2 - Inactive (неактивный)")

    status_choice = input("Ваш выбор (1/2): ").strip()
    if status_choice == '1':
        status = 'active'
    elif status_choice == '2':
        status = 'inactive'
    else:
        print("Ошибка: Выберите 1 или 2. Установлен статус 'active'")
        status = 'active'

    # Генерация нового ID
    if users:
        new_id = max(user['id'] for user in users) + 1
    else:
        new_id = 1

    new_user = {
        'id': new_id,
        'name': name,
        'email': email,
        'city': city,
        'status': status
    }

    users.append(new_user)
    print(f"Пользователь '{name}' успешно добавлен с ID {new_id} (статус: {status})")
    return users


def find_user_by_name(users):
    if not users:
        print("Список пользователей пуст")
        return

    search_term = input("Введите имя для поиска: ").strip().lower()
    if not search_term:
        print("Ошибка: Введите строку для поиска")
        return

    found_users = [user for user in users if search_term in user['name'].lower()]

    if not found_users:
        print("Пользователи не найдены")
        return

    print(f"\n--- Найдено пользователей: {len(found_users)} ---")
    display_users(found_users)


def delete_user_by_id(users):
    if not users:
        print("Список пользователей пуст")
        return users

    display_users(users)

    try:
        user_id = int(input("\nВведите ID пользователя для удаления: "))
    except ValueError:
        print("Ошибка: Введите корректный числовой ID")
        return users

    for i, user in enumerate(users):
        if user['id'] == user_id:
            confirm = input(f"Вы уверены, что хотите удалить пользователя '{user['name']}'? (y/n): ").lower()
            if confirm == 'y':
                deleted_user = users.pop(i)
                print(f"Пользователь '{deleted_user['name']}' успешно удален")
                return users
            else:
                print("Удаление отменено")
                return users

    print(f"Ошибка: Пользователь с ID {user_id} не найден")
    return users


def change_user_status(users):
    if not users:
        print("Список пользователей пуст")
        return users

    display_users(users)

    try:
        user_id = int(input("\nВведите ID пользователя для изменения статуса: "))
    except ValueError:
        print("Ошибка: Введите корректный числовой ID")
        return users

    for user in users:
        if user['id'] == user_id:
            print(f"\nТекущий статус пользователя '{user['name']}': {user['status']}")
            print("Выберите новый статус:")
            print("1 - Active (активный)")
            print("2 - Inactive (неактивный)")

            choice = input("Ваш выбор (1/2): ").strip()
            if choice == '1':
                user['status'] = 'active'
                print(f"Статус изменен на 'active'")
            elif choice == '2':
                user['status'] = 'inactive'
                print(f"Статус изменен на 'inactive'")
            else:
                print("Ошибка: Неверный выбор. Статус не изменен")

            return users

    print(f"Ошибка: Пользователь с ID {user_id} не найден")
    return users


def show_menu():
    print("\n" + "=" * 50)
    print("          МЕНЕДЖЕР ПОЛЬЗОВАТЕЛЕЙ")
    print("=" * 50)
    print("1 — Показать всех пользователей")
    print("2 — Добавить нового пользователя")
    print("3 — Найти пользователя по имени")
    print("4 — Удалить пользователя по ID")
    print("5 — Изменить статус пользователя")
    print("6 — Сохранить изменения в файл")
    print("7 — Выйти из программы")
    print("=" * 50)


def main():
    print("Загрузка данных...")
    users = load_users()
    print(f"Загружено пользователей: {len(users)}")

    while True:
        show_menu()

        try:
            choice = input("\nВыберите пункт меню (1-7): ").strip()

            if choice == '1':
                display_users(users)

            elif choice == '2':
                users = add_user(users)

            elif choice == '3':
                find_user_by_name(users)

            elif choice == '4':
                users = delete_user_by_id(users)

            elif choice == '5':
                users = change_user_status(users)

            elif choice == '6':
                if save_users(users):
                    print("Изменения успешно сохранены в файл")
                else:
                    print("Ошибка при сохранении изменений")

            elif choice == '7':
                save_users(users)
                print("Данные сохранены. Выход из программы...")
                break

            else:
                print("Ошибка: Выберите пункт меню от 1 до 7")

        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем")
            save_users(users)
            break
        except Exception as e:
            print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()