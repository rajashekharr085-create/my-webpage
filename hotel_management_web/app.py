from flask import Flask, flash, render_template, request, redirect, url_for

app = Flask(__name__)
app.secret_key = "taj_secret_key"

# ---------------------------
# Sample in-memory data
# ---------------------------
customers = {}
rooms = {
    "101": {"type": "Deluxe", "price": 2000, "status": "Available", "customer_id": None},
    "102": {"type": "Suite", "price": 3500, "status": "Available", "customer_id": None},
    "103": {"type": "Super Deluxe", "price": 3000, "status": "Available", "customer_id": None},
    "104": {"type": "Economy", "price": 1500, "status": "Available", "customer_id": None},
}

# ---------------------------
# Home Page
# ---------------------------
@app.route("/")
def home():
    return render_template("index.html", rooms=rooms)

# ---------------------------
# Add Customer
# ---------------------------
@app.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        # your logic to save customer...
        flash("✅ Customer added successfully!", "success")
        return redirect(url_for('home'))
    return render_template('add_customer.html')
# ---------------------------
# Book Room
# ---------------------------
@app.route('/book_room', methods=['GET', 'POST'])
def book_room():
    if request.method == 'POST':
        customer_id = request.form.get('cid')
        room_no = request.form.get('room_no')

        # Example logic — replace with your actual data structure:
        if room_no in rooms:
            if rooms[room_no]['status'] == 'Available':
                rooms[room_no]['status'] = 'Booked'
                # You can link this room to the customer in your database/list here
                flash("✅ Room booked successfully!", "success")
            else:
                flash("⚠️ Room is already booked or occupied!", "warning")
        else:
            flash("❌ Invalid Room Number!", "error")

        return redirect(url_for('home'))

    return render_template('book_room.html', rooms=rooms)

# ---------------------------
# Check-In
# ---------------------------
@app.route('/checkin', methods=['GET', 'POST'])
def checkin():
    if request.method == 'POST':
        cid = request.form['cid']
        # your checkin logic here...
        flash("✅ Customer checked in successfully!", "success")
        return redirect(url_for('home'))
    return render_template('checkin.html')

# ---------------------------
# Check-Out + Billing
# ---------------------------
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        room_no = request.form.get('room_no')

        if room_no in rooms:
            if rooms[room_no]['status'] == 'Checked-In':
                rooms[room_no]['status'] = 'Available'
                flash(f"✅ Room {room_no} successfully checked out!")
            else:
                flash(f"⚠️ Room {room_no} is not currently checked in.")
        else:
            flash(f"❌ Room {room_no} not found.")

        return redirect(url_for('checkout'))

    return render_template('checkout.html')

# ---------------------------
# Booking Records
# ---------------------------
@app.route('/records')
def records():
    # Assuming you already have a dictionary called rooms that stores all room info
    # Example: rooms = {101: {'type': 'Deluxe', 'price': 3500, 'status': 'Booked'}}
    if not rooms:
        flash("⚠️ No room records found yet.")
    return render_template('records.html', rooms=rooms)


@app.route("/customers")
def customers():
    return render_template("customers.html", customers=customers)

# ---------------------------
# Run App
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)
