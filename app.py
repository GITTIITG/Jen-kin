from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello from Flask!'

if __name__ == '__main__':
    # listen on all interfaces so Docker/Jenkins can access it
    app.run(host='0.0.0.0', port=5000)
