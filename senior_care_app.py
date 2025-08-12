import streamlit as st
from datetime import datetime, timedelta


"""
Простое демонстрационное веб‑приложение, которое моделирует сервис по
соединению пожилых людей с сиделками и помощниками. Приложение
предназначено для русскоязычной аудитории. Оно позволяет пожилым
пользователям просмотреть список зарегистрированных помощников и
записаться к ним, а потенциальным сиделкам — подать заявку и указать
свои контактные данные. Все данные хранятся в памяти сеанса Streamlit.

Данное приложение не требует внешней базы данных и служит примером
концепции, описанной в руководствах по перспективным идеям мобильных
приложений. Приложение основано на идее «помощника по уходу за
пожилыми»: по прогнозам, с ростом числа пожилых людей возрастёт
потребность в сервисах, которые помогают находить сиделок и получать
напоминания о лекарствах【53027725886646451†L477-L489】.
"""

# Инициализация данных в session_state
if "caregivers" not in st.session_state:
    # Примеры предварительных сиделок, чтобы список был не пустым
    # Каждому сиделке добавляем поле rating. В будущем здесь можно
    # хранить усреднённый рейтинг по отзывам клиентов. Сейчас эти
    # значения выбраны произвольно для демонстрации работы поиска и
    # отображения рейтинга.
    st.session_state.caregivers = [
        {
            "name": "Анна Петрова",
            "city": "Алматы",
            "specialization": "Помощь по дому, приготовление еды",
            "contact": "+7 700 123‑45‑67",
            "rating": 4.8,
        },
        {
            "name": "Ольга Сидорова",
            "city": "Нур-Султан",
            "specialization": "Сопровождение на прогулках, контроль приёма лекарств",
            "contact": "+7 701 765‑43‑21",
            "rating": 4.5,
        },
    ]

if "appointments" not in st.session_state:
    st.session_state.appointments = []

st.set_page_config(page_title="Сервис помощи пожилым", page_icon="🤝", layout="centered")
st.title("Сервис помощи пожилым")
st.subheader("Поиск сиделок и регистрация для помощи")

role = st.sidebar.selectbox(
    "Выберите ваш статус:",
    [
        "Я пожилой человек",
        "Я помощник (сиделка)",
        "Просмотреть мои записи",
        "О приложении",
    ],
)

# Функция для отображения списка помощников и записи на приём
def show_caregivers_list():
    """
    Отображает список доступных сиделок с возможностью поиска и
    записи. Пользователь может вводить текст в поле поиска, чтобы
    отфильтровать сиделок по имени или городу. Для каждой сиделки
    показывается её рейтинг в виде звёзд и числового значения. Нажатие
    кнопки "Записаться" переводит приложение в режим бронирования.
    """
    st.header("Доступные помощники")
    if not st.session_state.caregivers:
        st.info(
            "Пока нет зарегистрированных помощников. Попробуйте позже или попросите кого‑то зарегистрироваться."
        )
        return

    # Поле поиска: позволяет искать по имени или городу (регистр не важен)
    search_query = st.text_input(
        "Поиск по имени или городу", "", placeholder="Начните вводить имя или город..."
    )
    lower_query = search_query.strip().lower()

    for idx, caregiver in enumerate(st.session_state.caregivers):
        # Фильтрация по имени или городу
        if lower_query and not (
            caregiver["name"].lower().find(lower_query) >= 0
            or caregiver["city"].lower().find(lower_query) >= 0
        ):
            continue
        with st.container():
            # Имя и город
            st.markdown(f"**{caregiver['name']}** — {caregiver['city']}")
            # Специализация
            st.markdown(f"*Специализация:* {caregiver['specialization']}")
            # Контакт
            st.markdown(f"*Контакт:* {caregiver['contact']}")
            # Рейтинг, если есть
            rating = caregiver.get("rating")
            if rating:
                stars = "⭐" * int(round(rating))
                st.markdown(f"*Рейтинг:* {stars} ({rating:.1f})")
            # Кнопка записи
            if st.button(f"Записаться к {caregiver['name']}", key=f"book_{idx}"):
                st.session_state.selected_caregiver = caregiver
                st.session_state.booking_mode = True

# Функция для отображения формы записи
def show_booking_form():
    caregiver = st.session_state.get("selected_caregiver")
    if not caregiver:
        return
    st.header(f"Запись к {caregiver['name']}")
    st.markdown(f"**Город:** {caregiver['city']}")
    st.markdown(f"**Специализация:** {caregiver['specialization']}")
    st.markdown(f"**Контакт:** {caregiver['contact']}")
    # Форма записи
    with st.form("booking_form"):
        date = st.date_input("Дата встречи", value=datetime.now().date())
        time = st.time_input("Время", value=(datetime.now() + timedelta(hours=1)).time())
        notes = st.text_area("Комментарий (необязательно)")
        submitted = st.form_submit_button("Подтвердить запись")
        if submitted:
            appointment = {
                "caregiver": caregiver,
                "date": date.strftime("%d.%m.%Y"),
                "time": time.strftime("%H:%M"),
                "notes": notes,
            }
            st.session_state.appointments.append(appointment)
            st.success("Запись успешно создана! Помощник свяжется с вами по указанным контактам.")
            # Сброс режима бронирования
            st.session_state.booking_mode = False
            st.session_state.selected_caregiver = None

# Функция для регистрации нового помощника
def register_caregiver():
    st.header("Регистрация помощника")
    st.write("Пожалуйста, заполните форму, чтобы добавить себя в список.")
    with st.form("registration_form"):
        name = st.text_input("Имя и фамилия")
        city = st.text_input("Город")
        specialization = st.text_input("Специализация (вид помощи)")
        contact = st.text_input("Контакт (телефон или email)")
        submitted = st.form_submit_button("Зарегистрироваться")
        if submitted:
            if not (name and city and specialization and contact):
                st.warning("Пожалуйста, заполните все поля перед отправкой.")
            else:
                new_caregiver = {
                    "name": name,
                    "city": city,
                    "specialization": specialization,
                    "contact": contact,
                    # Новые сиделки получают базовый рейтинг; позднее его можно
                    # обновлять после получения отзывов.
                    "rating": 4.0,
                }
                st.session_state.caregivers.append(new_caregiver)
                st.success("Спасибо за регистрацию! Теперь вы в списке доступных помощников.")

# Функция для отображения списка записей
def show_appointments():
    st.header("Мои записи")
    if not st.session_state.appointments:
        st.info("У вас пока нет записей.")
        return
    for i, appt in enumerate(st.session_state.appointments, start=1):
        cg = appt["caregiver"]
        st.markdown(f"**Запись #{i}:**")
        st.markdown(f"Помощник: {cg['name']} ({cg['city']})")
        st.markdown(f"Дата и время: {appt['date']} в {appt['time']}")
        if appt["notes"]:
            st.markdown(f"Комментарий: {appt['notes']}")
        st.markdown("---")

# Функция для информации об приложении
def about_app():
    st.header("О приложении")
    st.markdown(
        """
        Это демонстрационный сервис, который реализует идею приложения помощи
        пожилым людям и связи их с сиделками. В отчёте Designveloper
        говорится, что подобные сервисы могут быть востребованы в будущем, так как
        рост числа пожилых людей увеличивает спрос на уход и поддержку【530277258866646451†L477-L489】.

        Используйте боковое меню для выбора роли: пожилой пользователь может
        выбрать помощника и записаться на удобное время, а сиделка — заполнить
        форму и добавить свои услуги в базу. Информация хранится локально
        (пока вы не перезагрузите страницу).
        """
    )


# Основная логика интерфейса
if role == "Я пожилой человек":
    if st.session_state.get("booking_mode"):
        show_booking_form()
    else:
        show_caregivers_list()
elif role == "Я помощник (сиделка)":
    register_caregiver()
elif role == "Просмотреть мои записи":
    show_appointments()
elif role == "О приложении":
    about_app()
