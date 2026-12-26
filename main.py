from flask import Flask,render_template,url_for,request
import requests

API_KEY = "https://api.npoint.io/82d07b4e971c5dbfafd1"

app = Flask(__name__)
@app.route('/')
def home():
        data = requests.get(API_KEY).json()
        return render_template("index.html")


@app.route('/about')
def about():
        return render_template("about.html")

@app.route('/contact')
def contact():
        return render_template("contact.html")


@app.route('/post', methods=['GET', 'POST'])
def post():
        if request.method == 'POST':
                username = request.form['user']
                e_address = request.form['email']
                phone = request.form['phone']
                msg = request.form['message']
                return render_template('post.html',
                                data = username,email = e_address,phone = phone,message = msg)
        return render_template("post.html")

@app.route('/one')
def one():
        data = requests.get(API_KEY).json()
        return render_template("one.html",data=data)




if __name__ == '__main__':
        app.run(debug=True)