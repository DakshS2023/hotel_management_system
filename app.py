from flask import *
import logging
app = Flask(__name__)


@app.route('/')
@app.route('/<username>')
def dashboard(username=None):
    if not username:
        return redirect(url_for('login'))
    elif username == 'manager':
        return redirect(url_for('main'))
    elif username == 'receptionist':
        return redirect(url_for('booking'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if validate_login(request.form['username'], request.form['password']):
            return redirect(url_for('dashboard', username=request.form['username']))
    else:
        pass
    return render_template('login.html', error=error)


def validate_login(username, password):
    if username == "manager" and password == "1":
        return True
    elif username == "receptionist" and password == "1234":
        return True
    return False

def login_user_in(username):
    if username == 'manager':
        return redirect

@app.route('/main_menu')
def main():
    return render_template('main_menu.html')

@app.route('/booking')
def booking():
    return render_template("booking_menu.html")

@app.route('/room')
def room():
    return render_template("room_menu.html")

@app.route('/guest')
def guest():
    return render_template("guest_menu.html")