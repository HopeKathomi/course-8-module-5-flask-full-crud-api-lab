
from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}


# In-memory database
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]


# CREATE an event
@app.route("/events", methods=["POST"])
def create_event():

    # Get JSON data from the request
    data = request.get_json()

    # Check that title was provided
    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    # Generate a new ID
    new_id = max([event.id for event in events], default=0) + 1

    # Create a new event
    new_event = Event(new_id, data["title"])

    # Add event to the list
    events.append(new_event)

    # Return the created event
    return jsonify(new_event.to_dict()), 201


# UPDATE an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):

    # Loop through the events
    for event in events:

        # Find the event with the matching ID
        if event.id == event_id:

            # Get JSON data
            data = request.get_json()

            # Check that title was provided
            if not data or not data.get("title"):
                return jsonify({"error": "Title is required"}), 400

            # Update the title
            event.title = data["title"]

            # Return updated event
            return jsonify(event.to_dict()), 200

    # Event was not found
    return jsonify({"error": "Event not found"}), 404


# DELETE an event
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):

    # Loop through the events
    for event in events:

        # Find the event with the matching ID
        if event.id == event_id:

            # Remove event from the list
            events.remove(event)

            # Return success message
            return jsonify({"message": "Event deleted successfully"}), 200

    # Event was not found
    return jsonify({"error": "Event not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)

