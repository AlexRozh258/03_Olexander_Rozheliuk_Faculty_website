# Faculty Website (Django)

Створено сайт для факультету правничих наук НаУКМА.  
Сайт містить інформацію про кафедри, освітні програми, викладачів та контакти факультету.

---

### 1. Клонування репозиторію
bash
git clone https://github.com/AlexRozh258/03_Olexander_Rozheliuk_Faculty_website.git
cd Faculty_website

2. Створення та активація віртуального середовища

Windows PowerShell:
py -3.12 -m venv venv
venv\Scripts\activate

3. Встановлення залежностей
pip install -r requirements.txt

4. Міграції бази даних
python manage.py migrate

5. Створення адміністратора
python manage.py createsuperuser

6. Запуск сервера
python manage.py runserver

Після цього сайт буде доступний за адресою:
http://127.0.0.1:8000/

7. Панель адміністратора
Доступна за адресою:
http://127.0.0.1:8000/admin/

Через неї можна додавати/редагувати:
кафедри
спеціальності
викладачів
текст головної сторінки