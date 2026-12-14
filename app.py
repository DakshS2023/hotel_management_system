
from flask import *
import logging
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user,
)
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.logger.setLevel(logging.INFO)

# =========================
# LOGIN
# =========================

app.config["SECRET_KEY"] = 'secret_key'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///hotel_management.db"

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = "login"

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        remember = bool(request.form.get("remember"))

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user, remember=remember)
            next_page = request.args.get("next")
            if next_page and next_page.startswith("/"):
                return redirect(next_page)
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


# =========================
# DASHBOARD
# =========================

@app.route('/')
# @login_required
def dashboard():
    if not current_user:
        return redirect(url_for('login'))
    elif current_user.username == 'manager':
        return redirect(url_for('main'))
    else:
        return redirect(url_for('booking'))


# =========================
# MAIN MENU
# =========================

@app.route('/main_menu')
@login_required
def main():
    return render_template('main_menu.html')


# =========================
# GUEST MENU
# =========================

@app.route('/guest')
@login_required
def guest():
    return render_template('guest_menu.html')


@app.route('/guest/add', methods=['GET', 'POST'])
@login_required
def add_guest():
    return render_template('add_guest.html')


@app.route('/guest/search')
@login_required
def search_guest():
    return render_template('search_guest.html')


@app.route('/guest/list')
@login_required
def show_all_guest():
    return render_template('show_all_guest.html')


@app.route('/guest/update', methods=['GET', 'POST'])
@login_required
def update_guest_contact():
    return render_template('update_guest_contact.html')


@app.route('/guest/delete', methods=['GET', 'POST'])
@login_required
def delete_guest():
    return render_template('delete_guest.html')


# =========================
# ROOM MENU
# =========================

@app.route('/room')
@login_required
def room():
    return render_template('room_menu.html')


@app.route('/room/add', methods=['GET', 'POST'])
@login_required
def add_room():
    return render_template('add_room.html')


@app.route('/room/search')
@login_required
def search_room():
    return render_template('search_room.html')


@app.route('/room/list')
@login_required
def show_all_room():
    return render_template('show_all_room.html')


@app.route('/room/update', methods=['GET', 'POST'])
@login_required
def update_room_status():
    return render_template('update_room_status.html')


@app.route('/room/delete', methods=['GET', 'POST'])
@login_required
def delete_room():
    return render_template('delete_room.html')


# =========================
# BOOKING MENU
# =========================

@app.route('/booking')
@login_required
def booking():
    return render_template('booking_menu.html')


@app.route('/booking/create', methods=['GET', 'POST'])
@login_required
def create_booking():
    return render_template('create_booking.html')


@app.route('/booking/list')
@login_required
def show_all_booking():
    return render_template('show_all_booking.html')


@app.route('/booking/cancel', methods=['GET', 'POST'])
@login_required
def cancel_booking():
    return render_template('cancel_booking.html')


@app.route('/booking/check_in', methods=['GET', 'POST'])
@login_required
def check_in():
    return render_template('check_in.html')


@app.route('/booking/check_out', methods=['GET', 'POST'])
@login_required
def check_out():
    return render_template('check_out.html')


# =========================
# START APPLICATION
# =========================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Generates the SQLite file and all defined tables

        if not User.query.filter_by(username="manager").first():
            test_user = User(username="manager")
            test_user.set_password("1")
            db.session.add(test_user)
            db.session.commit()

        if not User.query.filter_by(username="receptionist").first():
            test_user = User(username="receptionist")
            test_user.set_password("1")
            db.session.add(test_user)
            db.session.commit()

    app.run(debug=True)
