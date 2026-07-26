from flask import Flask, render_template, redirect, url_for
from flask_moment import Moment
from datetime import datetime

app = Flask(__name__)
moment = Moment(app)


@app.route('/')
def index():
    return render_template('page.html',
                           title='Flask Route Explorer',
                           message='Running using the command line. '
                                   'Use the navigation above to explore every route.')


@app.route('/home')
def home():
    return render_template('page.html',
                           title='Home',
                           message='Welcome to the Home Page.')


@app.route('/about')
def about():
    return render_template('page.html',
                           title='About',
                           message='This is the About Page.')


@app.route('/contact/<con>')
def contact(con):
    return render_template('page.html',
                           title='Contact',
                           message='Hi, I am %s. This is my Contact Page!' % con)


@app.route('/user/<name>')
def user(name):
    if name == 'about':
        return redirect(url_for('about'))
    elif name == 'home':
        return redirect(url_for('home'))
    else:
        return redirect(url_for('contact', con=name))


@app.route('/time')
def timee():
    current_time = datetime.utcnow()
    return render_template('index.html', time=current_time)


if __name__ == '__main__':
    app.run(debug=True)
