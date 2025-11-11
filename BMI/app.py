from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        weight = float(request.form['weight'])
        height = float(request.form['height']) / 100  # convert cm → meters
        bmi = round(weight / (height ** 2), 2)

        # BMI category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        return render_template('result.html', bmi=bmi, category=category)
    except:
        return "Invalid input. Please enter numeric values only."

if __name__ == '__main__':
    app.run(debug=True)
