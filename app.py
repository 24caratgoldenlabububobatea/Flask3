from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Hjemmeside</h1>"

@app.route('/Kat')
def about_me():
    return """
    <h2>Kat!!!</h2>
    <p>Jeg er Jonathan Rasmussen og liker meow meow</p>
    """

@app.route('/Hund')
def about_me():
    return """
    <h2>Hund...</h2>
    <p>Jeg er Jonathan Rasmussen og liker ikke hund</p>
    """

@app.route('/Film')
def about_me():
    return """
    <h2>Kat!!!</h2>
    <p>Jeg er Jonathan Rasmussen og liker film < katt.</p>
    """
if __name__ == "__main__":
    app.run(debug=True)
