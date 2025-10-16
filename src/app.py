from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Ciao docker sono davide!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) 

    #ensure the app runs on all interfaces and port 5000