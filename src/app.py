from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello():
    return 'Hello World!'

@app.route('/add', methods=['GET'])
def add():
    """Сложение"""
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        return str(a + b)
    except:
        return 'Ошибка: нужны числа a и b'

@app.route('/sub', methods=['GET'])
def sub():
    """Вычитание"""
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        return str(a - b)
    except:
        return 'Ошибка: нужны числа a и b'

@app.route('/mul', methods=['GET'])
def mul():
    """Умножение"""
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        return str(a * b)
    except:
        return 'Ошибка: нужны числа a и b'

@app.route('/div', methods=['GET'])
def div():
    """Деление"""
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        if b == 0:
            return 'Ошибка: деление на ноль'
        return str(a / b)
    except:
        return 'Ошибка: нужны числа a и b'

if __name__ == '__main__':
    app.run(debug=True)