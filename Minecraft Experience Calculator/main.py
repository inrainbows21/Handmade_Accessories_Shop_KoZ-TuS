from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    number=0
    number1=0
    xpremaining=0
    if request.method == 'POST':
        number = request.form.get('num', '')
        number1 = request.form.get('num1', '')
        if number.isdigit() and number1.isdigit():
            number = int(number)
            number1 = int(number1)
            xpremaining = number1 - number
        else:
            xpremaining = "(┛ಠ‸ಠ)┛почему это не число?"
    
    return render_template('dz.html', num=number, num1=number1, xp=xpremaining)
app.run(debug=True)