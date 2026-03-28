# Akshat Bodani - Portfolio Website
# This is a simple Flask app that serves your portfolio

from flask import Flask, render_template

# Create the Flask app
app = Flask(__name__)

# This is a "route" - it tells Flask what to show when someone visits your website
@app.route("/")
def home():
    return render_template("index.html")

# This runs the website on your computer
if __name__ == "__main__":
    print("Your portfolio is running at: http://127.0.0.1:5000")
    app.run(debug=True)
