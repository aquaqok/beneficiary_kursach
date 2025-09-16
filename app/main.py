from app.controllers.auth_controller import register_user, login_user
from app.controllers.beneficiary_controller import add_beneficiary, get_all_beneficiaries, get_beneficiary_by_snils, update_beneficiary, delete_beneficiary
from app.controllers.benefit_controller import add_benefit, get_all_benefits
from app.controllers.beneficiary_benefit_controller import assign_benefit_to_beneficiary, get_benefits_for_beneficiary
from app.controllers.certificate_controller import issue_certificate, get_all_certificates, get_certificates_by_beneficiary
from app.controllers.event_log_controller import log_event, get_all_events
from app.views.main_view import show_users, show_beneficiaries, show_benefits, show_certificates, show_events
from app.models.user import User
from app.models.beneficiary import Beneficiary
from app.models.benefit import Benefit
from app.models.issued_certificate import IssuedCertificate
from app.models.event_log import EventLog
from datetime import date

def auth_menu():
    """Меню авторизации"""
    while True:
        print("\n" + "="*50)
        print("1. Регистрация")
        print("2. Вход")
        print("3. Выход")
        choice = input("Выберите: ")

        if choice == "1":
            register_menu()
        elif choice == "2":
            user = login_menu()
            if user:
                main_menu(user)
        elif choice == "3":
            exit()
        else:
            print("Неверный выбор.")

def register_menu():
    """Регистрация"""
    print("\n--- РЕГИСТРАЦИЯ ---")
    username = input("Логин: ")
    password = input("Пароль: ")
    full_name = input("ФИО: ")
    email = input("Email (опционально): ")
    role = input("Роль (admin/beneficiary/external): ") or "beneficiary"

    if register_user(username, password, full_name, email, role):
        print("Регистрация успешна!")
    else:
        print("Ошибка регистрации!")

def login_menu():
    """Вход"""
    login = input("Логин: ")
    password = input("Пароль: ")
    user = login_user(login, password)
    if user:
        print(f"Добро пожаловать, {user.full_name} ({user.role})!")
        return user
    else:
        print("Неверный логин или пароль.")
        return None

def main_menu(user: User):
    """Главное меню"""
    while True:
        print("\n" + "=" * 50)
        print("1. Все льготники")
        print("2. Добавить льготника")
        print("3. Поиск по СНИЛС")
        print("4. Управление льготами")
        print("5. Выдать справку")
        print("6. Журнал событий")
        print("7. Выход")
        choice = input("Выберите: ")

        if choice == "1":
            beneficiaries = get_all_beneficiaries()
            show_beneficiaries(beneficiaries)
        elif choice == "2":
            print("\n--- ДОБАВЛЕНИЕ ЛЬГОТНИКА ---")
            snils = input("СНИЛС: ")
            full_name = input("ФИО: ")
            birth_date_str = input("Дата рождения (YYYY-MM-DD): ")
            try:
                birth_date = date.fromisoformat(birth_date_str)
            except ValueError:
                print("Неверный формат даты!")
                continue
            address = input("Адрес: ")
            department = input("Подразделение: ")
            position = input("Должность: ")
            worked_years_str = input("Отработано лет (опционально): ") or None
            worked_years = int(worked_years_str) if worked_years_str else None
            retire_date_str = input("Дата выхода на пенсию (YYYY-MM-DD, опционально): ") or None
            retire_date = date.fromisoformat(retire_date_str) if retire_date_str else None

            if add_beneficiary(snils, full_name, birth_date, address, department, position, worked_years, retire_date):
                print("Льготник добавлен!")
                log_event(user.user_id, "add_beneficiary", f"Добавлен {full_name} (СНИЛС: {snils})")
            else:
                print("Ошибка добавления!")
        elif choice == "3":
            snils = input("Введите СНИЛС: ")
            b = get_beneficiary_by_snils(snils)
            if b:
                print(f"Найден: {b.full_name}, ДР: {b.date_of_birth}")
            else:
                print("Не найден.")
        elif choice == "4":
            manage_benefits_menu(user)
        elif choice == "5":
            print("\n--- ВЫДАЧА СПРАВКИ ---")
            snils = input("СНИЛС льготника: ")
            b = get_beneficiary_by_snils(snils)
            if not b:
                print("Льготник не найден!")
                continue
            cert_type = input("Тип справки: ")
            notes = input("Примечания: ")
            if issue_certificate(b.beneficiary_id, cert_type, notes, user.user_id):
                print("Справка выдана!")
                log_event(user.user_id, "issue_certificate", f"Выдана справка '{cert_type}' для {b.full_name}")
            else:
                print("Ошибка!")
        elif choice == "6":
            events = get_all_events()
            show_events(events)
        elif choice == "7":
            break
        else:
            print("Неверный выбор.")

def manage_benefits_menu(user: User):
    """Управление льготами"""
    while True:
        print("\n" + "=" * 50)
        print("1. Все льготы")
        print("2. Добавить льготу")
        print("3. Назначить льготу льготнику")
        print("4. Вернуться")
        choice = input("Выберите: ")

        if choice == "1":
            benefits = get_all_benefits()
            show_benefits(benefits)
        elif choice == "2":
            name = input("Название льготы: ")
            desc = input("Описание: ")
            basis = input("Правовое основание: ")
            if add_benefit(name, desc, basis):
                print("Льгота добавлена!")
                log_event(user.user_id, "add_benefit", f"Добавлена льгота '{name}'")
        elif choice == "3":
            snils = input("СНИЛС льготника: ")
            b = get_beneficiary_by_snils(snils)
            if not b:
                print("Не найден!")
                continue
            benefit_id = input("ID льготы: ")
            start_date_str = input("Дата начала (YYYY-MM-DD): ")
            end_date_str = input("Дата окончания (YYYY-MM-DD, опционально): ") or None
            try:
                start_date = date.fromisoformat(start_date_str)
                end_date = date.fromisoformat(end_date_str) if end_date_str else None
            except ValueError:
                print("Неверный формат даты!")
                continue
            if assign_benefit_to_beneficiary(b.beneficiary_id, int(benefit_id), start_date, end_date):
                print("Льгота назначена!")
                log_event(user.user_id, "assign_benefit", f"Назначена льгота ID {benefit_id} для {b.full_name}")
            else:
                print("Ошибка!")
        elif choice == "4":
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    from app.db.database import init_db
    init_db()
    auth_menu()