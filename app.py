
from flask import *
import logging

app = Flask(__name__)
app.logger.setLevel(logging.INFO)


# =========================
# DASHBOARD
# =========================

@app.route('/')
@app.route('/<username>')
def dashboard(username=None):
    if not username:
        return redirect(url_for('login'))
    elif username == 'manager':
        return redirect(url_for('main'))
    elif username == 'receptionist':
        return redirect(url_for('booking'))

    return redirect(url_for('login'))


# =========================
# LOGIN / LOGOUT
# =========================

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None

    if request.method == 'POST':
        if validate_login(
            request.form['username'],
            request.form['password']
        ):
            return redirect(url_for(
                'dashboard',
                username=request.form['username']
            ))
        else:
            error = 'Invalid username or password'

    return render_template('login.html', error=error)


def validate_login(username, password):
    if username == "manager" and password == "1":
        return True
    elif username == "receptionist" and password == "1234":
        return True
    return False


@app.route('/logout', methods=['POST'])
def logout():
    return redirect(url_for('login'))


# =========================
# MAIN MENU
# =========================

@app.route('/main_menu')
def main():
    return render_template('main_menu.html')


# =========================
# GUEST MENU
# =========================

@app.route('/guest')
def guest():
    return render_template('guest_menu.html')


@app.route('/guest/add', methods=['GET', 'POST'])
def add_guest():
    return render_template('add_guest.html')


@app.route('/guest/search')
def search_guest():
    return render_template('search_guest.html')


@app.route('/guest/list')
def show_all_guest():
    return render_template('show_all_guest.html')


@app.route('/guest/update', methods=['GET', 'POST'])
def update_guest_contact():
    return render_template('update_guest_contact.html')


@app.route('/guest/delete', methods=['GET', 'POST'])
def delete_guest():
    return render_template('delete_guest.html')


# =========================
# ROOM MENU
# =========================

@app.route('/room')
def room():
    return render_template('room_menu.html')


@app.route('/room/add', methods=['GET', 'POST'])
def add_room():
    return render_template('add_room.html')


@app.route('/room/search')
def search_room():
    return render_template('search_room.html')


@app.route('/room/list')
def show_all_room():
    return render_template('show_all_room.html')


@app.route('/room/update', methods=['GET', 'POST'])
def update_room_status():
    return render_template('update_room_status.html')


@app.route('/room/delete', methods=['GET', 'POST'])
def delete_room():
    return render_template('delete_room.html')


# =========================
# BOOKING MENU
# =========================

@app.route('/booking')
def booking():
    return render_template('booking_menu.html')


@app.route('/booking/create', methods=['GET', 'POST'])
def create_booking():
    return render_template('create_booking.html')


@app.route('/booking/list')
def show_all_booking():
    return render_template('show_all_booking.html')


@app.route('/booking/cancel', methods=['GET', 'POST'])
def cancel_booking():
    return render_template('cancel_booking.html')


@app.route('/booking/check_in', methods=['GET', 'POST'])
def check_in():
    return render_template('check_in.html')


@app.route('/booking/check_out', methods=['GET', 'POST'])
def check_out():
    return render_template('check_out.html')


# =========================
# START APPLICATION
# =========================

if __name__ == '__main__':
    app.run(debug=True)
