from flask import Flask, session, render_template, request, redirect, send_file
from flask_session import Session
import json

from ai_service import generate_itinerary
from settings import SECRET_KEY, GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET
from auth_service import init_oauth
from auth_routes import auth_bp
from db_service import (
    init_db, save_trip, get_trips_by_user,
    get_trip_by_id, delete_trip
)
from pdf_service import generate_itinerary_pdf

app = Flask(__name__)
init_db()

app.config["SECRET_KEY"] = SECRET_KEY
app.config["SESSION_TYPE"] = "filesystem"
app.config["GOOGLE_CLIENT_ID"] = GOOGLE_CLIENT_ID
app.config["GOOGLE_CLIENT_SECRET"] = GOOGLE_CLIENT_SECRET

Session(app)
init_oauth(app)
app.register_blueprint(auth_bp, url_prefix="/auth")


@app.route("/")
def home():
    return render_template("home.html", user=session.get("user"))


@app.route("/my-trips")
def my_trips():
    if "user" not in session:
        return redirect("/")
    trips = get_trips_by_user(session["user"]["email"])
    return render_template("my_trips.html", trips=trips, user=session["user"])


@app.route("/create-trip", methods=["GET", "POST"])
def create_trip():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        itinerary = generate_itinerary(
            request.form["destination"],
            int(request.form["days"]),
            request.form["budget"],
            request.form.getlist("interests")
        )

        save_trip(
            session["user"]["email"],
            request.form["destination"],
            int(request.form["days"]),
            request.form["budget"],
            request.form.getlist("interests"),
            json.dumps(itinerary)
        )
        return redirect("/my-trips")

    return render_template("create_trip.html", user=session["user"])


@app.route("/trip/<int:trip_id>")
def view_trip(trip_id):
    if "user" not in session:
        return redirect("/")

    trip = get_trip_by_id(trip_id, session["user"]["email"])
    itinerary = json.loads(trip["itinerary"])

    return render_template(
        "itinerary.html",
        trip=trip,
        itinerary=itinerary,
        user=session["user"]
    )


@app.route("/trip/<int:trip_id>/delete", methods=["POST"])
def delete_trip_route(trip_id):
    if "user" not in session:
        return redirect("/")
    delete_trip(trip_id, session["user"]["email"])
    return redirect("/my-trips")


@app.route("/public/trip/<int:trip_id>")
def public_trip(trip_id):
    trip = get_trip_by_id(trip_id, None)
    itinerary = json.loads(trip["itinerary"])
    return render_template("itinerary.html", trip=trip, itinerary=itinerary, user=None)


@app.route("/trip/<int:trip_id>/pdf")
def download_pdf(trip_id):
    if "user" not in session:
        return redirect("/")
    trip = get_trip_by_id(trip_id, session["user"]["email"])
    path = generate_itinerary_pdf(trip)
    return send_file(path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)