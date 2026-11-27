
import csv
import os
from pathlib import Path

from flask import Flask, render_template, redirect, url_for
from flask_bootstrap import Bootstrap

from forms import CafeForm


# Initialize Flask
app = Flask(__name__)

# Application configuration
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-only-secret-key"
)

# Initialize Bootstrap
Bootstrap(app)

# CSV file location
CSV_FILE = Path(__file__).resolve().parent / "cafe-data.csv"


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Display all cafes
@app.route("/cafes")
def cafes():
    with CSV_FILE.open(
        mode="r",
        newline="",
        encoding="utf-8"
    ) as csv_file:
        csv_data = csv.DictReader(csv_file)
        all_cafes = list(csv_data)

    return render_template("cafes.html", cafes=all_cafes)


# Add a new cafe
@app.route("/add", methods=["GET", "POST"])
def add_cafe():
    form = CafeForm()

    if form.validate_on_submit():

        new_cafe = [
            form.cafe.data,
            form.location.data,
            form.open_time.data,
            form.close_time.data,
            form.coffee_rating.data,
            form.wifi_rating.data,
            form.power.data
        ]

        with CSV_FILE.open(
            mode="a",
            newline="",
            encoding="utf-8"
        ) as csv_file:
            csv_writer = csv.writer(csv_file)
            csv_writer.writerow(new_cafe)

        return redirect(url_for("cafes"))

    return render_template("add.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)
