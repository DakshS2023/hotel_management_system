from flask import *
import logging
app = Flask(__name__)


@app.route('/')
def home():
    return '<p> Hello, World! </p>'

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if validate_login(request.form['username'], request.form['password']):
            return redirect('/')
    else:
        pass
    return render_template('login.html', error=error)


def validate_login(username, password):
    if username == "manager" and password == "1":
        return True
    elif username == "receptionist" and password == "1234":
        return True
    return False

def login_user_in():
    pass
 