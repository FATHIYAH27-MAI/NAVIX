
from flask import Flask, render_template, request

app = Flask(__name__)


# NAVIX DESTINATION DATA
destinations = {
    "IT Department": {
        "floor": "Level 6",
        "directions": [
            "Start from the Lobby.",
            "Proceed to the lift.",
            "Take the lift to Level 6.",
            "Exit the lift and follow the IT Department sign.",
            "The IT Department is located on Level 6."
        ]
    },

    "IT and Digital": {
        "floor": "Level 6",
        "directions": [
            "Start from the Lobby.",
            "Proceed to the lift.",
            "Take the lift to Level 6.",
            "Exit the lift and turn right.",
            "The IT and Digital office is on your right."
        ]
    },

    "IT NT": {
        "floor": "Level 6",
        "directions": [
            "Start from the Lobby.",
            "Proceed to the lift.",
            "Take the lift to Level 6.",
            "Exit the lift and turn left.",
            "The IT NT office is on your left."
        ]
    }
}


@app.route("/")
def home():

    current_location = "Lobby"

    selected_destination = request.args.get("destination")

    destination_info = destinations.get(selected_destination)

    return render_template(
        "index.html",
        current_location=current_location,
        selected_destination=selected_destination,
        destination_info=destination_info
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
