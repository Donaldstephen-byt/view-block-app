from flask import Flask, render_template

app = Flask(__name__)

# Landing page route
@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

@app.route('/')
def home():
    return render_template('index.html')   # your landing page

@app.route('/signup')   # <-- The URL users will visit
def signup():
    return render_template('signup.html')  # <-- make sure this file exists in /templates

if __name__ == '__main__':
    app.run(debug=True)
