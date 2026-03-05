# Student Management System (Django)

## 📌 Project Description

This project is a **Student Management System** built using **Django**.
It allows users to register, login, and manage student records with full CRUD functionality.

## 🚀 Features

* User Registration
* User Login & Logout
* Add Student
* Edit Student
* Delete Student
* Search Students by Name or Course
* Server-side validation
* Admin panel customization
* Authentication using Django

## 🛠 Technologies Used

* Python
* Django
* SQLite
* HTML
* CSS (basic)

## 📂 Project Structure

student_project/
│
├── student_project/
│   ├── settings.py
│   ├── urls.py
│
├── students/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   │
│   └── students/
│       ├── student_list.html
│       ├── student_form.html
│       └── student_confirm_delete.html
│
├── db.sqlite3
├── manage.py
└── requirements.txt

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

git clone https://github.com/your-username/student-management-system.git

### 2️⃣ Navigate to project folder

cd student-management-system

### 3️⃣ Create virtual environment

python -m venv env

### 4️⃣ Activate virtual environment

Windows:
env\Scripts\activate

### 5️⃣ Install dependencies

pip install -r requirements.txt

### 6️⃣ Apply migrations

python manage.py makemigrations
python manage.py migrate

### 7️⃣ Create superuser

python manage.py createsuperuser

### 8️⃣ Run the server

python manage.py runserver

### 9️⃣ Open browser

http://127.0.0.1:8000/login/

## 👤 Admin Panel

http://127.0.0.1:8000/admin/

Admin can manage all students from the Django admin panel.

## 📸 Screenshots

Screenshots of the application are included in the repository.

## 📄 License

This project is for educational purposes.
