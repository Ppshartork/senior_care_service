#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
senior_care_cli.py

Это простая консольная версия приложения "Сервис помощи пожилым". Она
позволяет демонстрировать основные функции сервиса без графического
интерфейса Streamlit: просмотр списка сиделок, запись на приём и
регистрация нового помощника. Все данные хранятся в памяти и теряются
после завершения программы.

Использование:
    python senior_care_cli.py

Вы будете взаимодействовать с приложением через текстовый ввод.
"""
from datetime import datetime, timedelta


def main():
    caregivers = [
        {
            "name": "Анна Петрова",
            "city": "Алматы",
            "specialization": "Помощь по дому, приготовление еды",
            "contact": "+7 700 123‑45‑67",
        },
        {
            "name": "Ольга Сидорова",
            "city": "Нур-Султан",
            "specialization": "Сопровождение на прогулках, контроль приёма лекарств",
            "contact": "+7 701 765‑43‑21",
        },
    ]
    appointments = []
    while True:
        print("\nСервис помощи пожилым\n")
        print("1. Я пожилой человек (записаться к сиделке)")
        print("2. Я помощник (зарегистрироваться)")
        print("3. Посмотреть мои записи")
        print("4. О приложении")
        print("5. Выйти")
        print("6. Удалить запись")
        choice = input("Выберите вариант (1-5): ").strip()
        if choice == "1":
            book_appointment(caregivers, appointments)
        elif choice == "2":
            register_caregiver(caregivers)
        elif choice == "3":
            show_appointments(appointments)
        elif choice == "4":
            about_app()
        elif choice == "5":
            print("Спасибо за использование сервиса. До свидания!")
            break
        elif choice == "6":
            delete_appointment(appointments)
        else:
            print("Некорректный выбор, попробуйте снова.")


def list_caregivers(caregivers):
    print("\nДоступные помощники:")
    for idx, cg in enumerate(caregivers, start=1):
        print(f"{idx}. {cg['name']} — {cg['city']} | {cg['specialization']} | {cg['contact']}")


def book_appointment(caregivers, appointments):
    if not caregivers:
        print("\nПока нет зарегистрированных помощников. Попробуйте позже.")
        return
    list_caregivers(caregivers)
    try:
        idx = int(input("Введите номер помощника для записи: "))
        caregiver = caregivers[idx - 1]
    except (ValueError, IndexError):
        print("Некорректный выбор. Возвращаемся в меню.")
        return
    date_input = input("Введите дату встречи (ДД.ММ.ГГГГ), оставьте пустым для сегодняшней: ").strip()
    if date_input:
        try:
            date = datetime.strptime(date_input, "%d.%m.%Y").date()
        except ValueError:
            print("Неверный формат даты. Используется сегодняшняя дата.")
            date = datetime.now().date()
    else:
        date = datetime.now().date()
    time_input = input("Введите время (ЧЧ:ММ), оставьте пустым для ближайшего часа: ").strip()
    if time_input:
        try:
            time = datetime.strptime(time_input, "%H:%M").time()
        except ValueError:
            print("Неверный формат времени. Используется ближайший час.")
            time = (datetime.now() + timedelta(hours=1)).time().replace(second=0, microsecond=0)
    else:
        time = (datetime.now() + timedelta(hours=1)).time().replace(second=0, microsecond=0)
    notes = input("Комментарий (необязательно): ").strip()
    appointments.append({"caregiver": caregiver, "date": date.strftime("%d.%m.%Y"), "time": time.strftime("%H:%M"), "notes": notes})
    print(f"Запись создана! {caregiver['name']} свяжется с вами по указанному контакту.")


def register_caregiver(caregivers):
    print("\nРегистрация нового помощника:")
    name = input("Имя и фамилия: ").strip()
    city = input("Город: ").strip()
    specialization = input("Специализация (вид помощи): ").strip()
    contact = input("Контакт (телефон или email): ").strip()
    if not (name and city and specialization and contact):
        print("Все поля обязательны. Регистрация отменена.")
        return
    caregivers.append({"name": name, "city": city, "specialization": specialization, "contact": contact})
    print("Регистрация завершена. Спасибо!")


def show_appointments(appointments):
    if not appointments:
        print("\nУ вас пока нет записей.")
        return
    print("\nВаши записи:")
    for i, appt in enumerate(appointments, start=1):
        cg = appt["caregiver"]
        print(f"{i}. Помощник: {cg['name']} ({cg['city']}) | Дата: {appt['date']} {appt['time']}")
        if appt["notes"]:
            print(f"   Комментарий: {appt['notes']}")


def about_app():
    print("\nО приложении:")
    print("Это консольная демонстрация сервиса помощи пожилым людям. Приложение основано на идее"\
          "\n\"помощника по уходу за пожилыми\" — прогнозируется, что с ростом числа пожилых людей"\
          "\nувеличится спрос на сервисы, помогающие находить сиделок и получать поддержку."\
          "\nВаши данные сохраняются только в памяти и не сохраняются после завершения программы.")


def delete_appointment(appointments):
    """Удалить запись по её номеру."""
    if not appointments:
        print("\nУ вас нет записей для удаления.")
        return
    print("\nСписок записей:")
    for i, appt in enumerate(appointments, start=1):
        cg = appt["caregiver"]
        print(f"{i}. Помощник: {cg['name']} ({cg['city']}) | Дата: {appt['date']} {appt['time']}")
    try:
        idx = int(input("Введите номер записи, которую хотите удалить: "))
        if 1 <= idx <= len(appointments):
            removed = appointments.pop(idx - 1)
            print(f"Запись {idx} удалена.")
        else:
            print("Неверный номер записи.")
    except ValueError:
        print("Некорректный ввод. Возвращаемся в меню.")


if __name__ == "__main__":
    main()
