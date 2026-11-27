
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, URL


class CafeForm(FlaskForm):
    cafe = StringField(
        "Cafe name",
        validators=[DataRequired()]
    )

    location = StringField(
        "Cafe Location on Google Maps (URL)",
        validators=[DataRequired(), URL()]
    )

    open_time = StringField(
        "Opening Time e.g. 8AM",
        validators=[DataRequired()]
    )

    close_time = StringField(
        "Closing Time e.g. 5:30PM",
        validators=[DataRequired()]
    )

    coffee_rating = StringField(
        "Coffee Rating",
        validators=[DataRequired()]
    )

    wifi_rating = StringField(
        "Wifi Strength Rating",
        validators=[DataRequired()]
    )

    power = StringField(
        "Power Socket Availability",
        validators=[DataRequired()]
    )

    submit = SubmitField("Submit")
