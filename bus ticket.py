
from flask import Flask, request, render_template_string
import random

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Bus Ticket Booking</title>
    <style>
        body {
            font-family: Arial;
            background: #e8f0fe;
            text-align: center;
            padding: 30px;
        }
        .container {
            background: white;
            width: 350px;
            margin: auto;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 0 10px #aaa;
        }
        input, select {
            width: 90%;
            padding: 10px;
            margin: 8px;
        }
        button {
            background: #087bdb;
            color: white;
            padding: 12px 25px;
            border: none;
            cursor: pointer;
            border-radius: 5px;
        }
        .ticket {
            background: #e4ffe4;
            padding: 15px;
            margin-top: 20px;
            text-align: left;
        }
    </style>
</head>
<body>

<div class="container">
    <h2>BUS TICKET BOOKING</h2>

    <form method="POST">
        <input type="text" name="name"
               placeholder="Passenger Name" required>

        <input type="number" name="age"
               placeholder="Age" min="1" required>

        <input type="text" name="from_city"
               placeholder="From City" required>

        <input type="text" name="to_city"
               placeholder="To City" required>

        <select name="choice" required>
            <option value="">Select Bus Type</option>
            <option value="1">Ordinary - Rs.300</option>
            <option value="2">AC - Rs.500</option>
            <option value="3">Volvo - Rs.800</option>
        </select>

        <input type="number" name="seats"
               placeholder="Number of Seats"
               min="1" required>

        <button type="submit">Book Ticket</button>
    </form>

    {% if ticket %}
    <div class="ticket">
        <h3>BOOKING CONFIRMED!</h3>
        <p>Booking ID: {{ ticket.id }}</p>
        <p>Passenger: {{ ticket.name }}</p>
        <p>Age: {{ ticket.age }}</p>
        <p>From: {{ ticket.source }}</p>
        <p>To: {{ ticket.destination }}</p>
        <p>Bus Type: {{ ticket.bus }}</p>
        <p>Seats: {{ ticket.seats }}</p>
        <h3>Total Fare: Rs.{{ ticket.total }}</h3>
        <b>Have a Safe Journey!</b>
    </div>
    {% endif %}
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def booking():
    ticket = None

    if request.method == "POST":
        name = request.form["name"]
        age = int(request.form["age"])
        source = request.form["from_city"]
        destination = request.form["to_city"]
        choice = int(request.form["choice"])
        seats = int(request.form["seats"])

        buses = {
            1: ("Ordinary", 300),
            2: ("AC", 500),
            3: ("Volvo", 800)
        }

        bus, fare = buses[choice]
        total = fare * seats

        ticket = {
            "id": "BUS" + str(random.randint(1000, 9999)),
            "name": name,
            "age": age,
            "source": source,
            "destination": destination,
            "bus": bus,
            "seats": seats,
            "total": total
        }

    return render_template_string(html, ticket=ticket)


if __name__ == "__main__":
    app.run(debug=True)
