# ☕ Cafe & WiFi Finder

A Flask web application that helps users discover cafes suitable for remote work by displaying their locations, opening hours, coffee ratings, WiFi strength, and power socket availability.

## Features

- View available cafes in a Bootstrap-styled table.
- Open cafe locations through Google Maps links.
- Add new cafes through a Flask-WTF form.
- Validate submitted Google Maps URLs.
- Store cafe information in a CSV file.
- Responsive homepage with custom CSS styling.

## Technologies Used

- Python
- Flask
- Flask-Bootstrap
- Flask-WTF
- WTForms
- HTML5
- CSS3
- CSV

## Project Structure

```text
coffeebackend-project/
├── main.py
├── forms.py
├── cafe-data.csv
├── requirements.txt
├── templates/
│   ├── index.html
│   ├── cafes.html
│   └── add.html
└── static/
    └── css/
        └── styles.css
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project directory:

```bash
cd coffeebackend-project
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python main.py
```

7. Open your browser:

```text
http://127.0.0.1:5000/
```

## Application Routes

| Route | Description |
|---|---|
| `/` | Homepage |
| `/cafes` | View all cafes |
| `/add` | Add a new cafe |

## Future Improvements

- Database integration with SQLite or PostgreSQL.
- Search and filter cafes by location.
- User authentication.
- Cafe reviews and ratings.
- Improved mobile experience.

## Author

Developed as a Python Flask web development project.