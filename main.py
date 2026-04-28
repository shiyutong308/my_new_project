from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, Render! 我成功上线啦！"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)