# 🍽️ Generate QR Code for Digital Restaurant Menu

A Django-based web application that allows restaurant owners to generate QR Codes for their digital menu links. Users simply enter the restaurant name and menu URL, and the application instantly creates a downloadable QR Code.

---

## 📌 Features

- Generate QR Codes from any restaurant menu URL
- Simple and user-friendly interface
- Form validation using Django Forms
- Download generated QR Code as PNG
- Responsive UI using Bootstrap
- Clean and easy-to-understand project structure

---

## 🛠️ Tech Stack

- Python
- Django
- HTML5
- Bootstrap 5
- QRCode Library
- Pillow

---

## 📂 Project Structure

'''
Generate-QR-Code-for-Digital-Restaurant-Menu/
│
├── django_qr/
│   ├── __init__.py
│   ├── asgi.py
│   ├── forms.py
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   └── wsgi.py
│
├── templates/
│   ├── generate_qr_code.html
│   └── qr_result.html
│
├── screenshots/
│   ├── home_page.png
│   └── generated_qr.png
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
'''

---

## 🚀 Installation

Clone the repository

'''bash
git clone https://github.com/Prerna-Kadam/Generate-QR-Code-for-Digital-Restaurant-Menu.git
'''

Go to project folder

'''bash
cd Generate-QR-Code-for-Digital-Restaurant-Menu
'''

Install dependencies

'''bash
pip install -r requirements.txt
'''

Run the Django server

'''bash
python manage.py runserver
'''

Open your browser

'''
http://127.0.0.1:8000/
'''

---

## 📸 Screenshots

### Home Page

![Home Page](screenshots/home_page.png)

### Generated QR Code

![Generated QR Code](screenshots/generated_qr.png)

---


## 💡 Future Improvements

- QR Code customization (size & color)
- Logo inside QR Code
- QR Code history
- User authentication
- Database integration
- Download in multiple formats

---

## Author

Prerna Kadam

- GitHub: https://github.com/Prerna-Kadam
- LinkedIn: https://www.linkedin.com/in/prernakadam09

---

⭐ If you found this project useful, consider giving it a star on GitHub.