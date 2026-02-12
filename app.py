from flask import Flask, render_template
hello = Flask(__name__)

@hello.route('/')
def home():
    return render_template('home.html')

@hello.route('/contact')
def contact():
    return render_template('contact.html')

@hello.route('/login')
def login():
    return render_template('Loginform.html')

@hello.route('/register')
def register():
    return render_template('register.html')

if __name__=="__main__":
    hello.run(debug=True)