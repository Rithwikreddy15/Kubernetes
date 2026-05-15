
from flask import Flask

# Initialize the Flask application
app = Flask(__name__)

@app.route("/")         
@app.route("/home")
def home():
    return "Home page"

@app.route("/about")
def about():
    return "About page"

@app.route("/contact")
def contact():
    return "Contact page"

# Run the app
if __name__ == "__main__":
    app.run(debug=True, port=9000, host='0.0.0.0')
