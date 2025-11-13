from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
from whisky_snack import whisky_snack
from whisky_information import whisky

app = Flask(__name__)

@app.route('/')
def go_age_check():
    return render_template('age_check.html', error_message=None)

@app.route('/age_check', methods=['POST'])
def check_age():
    try:
        birth_year = int(request.form['birth_year'])
        current_year = datetime.now().year
        age = current_year - birth_year

        if age >= 19 and birth_year >= 1900:
            return redirect(url_for('whisky_guide_page'))
        elif birth_year < 1900 or birth_year > current_year:
            error = "출생년도를 올바르게 입력해주세요"
            return render_template('age_check.html', error_message=error)
        else:
            error = "인증실패: 19세 미만은 입장이 불가능합니다."
            return render_template('age_check.html', error_message=error)
    
    except ValueError:
        error = "출생년도를 다시 입력해주세요."
        return render_template('age_check.html', error_message=error)

@app.route('/what_is_whisky')
def go_what_is_whisky():
    return render_template('what_is_whisky.html')

@app.route('/guide')
def whisky_guide_page():
    return render_template('whisky_guide.html')

@app.route('/storage_tips')
def go_storage_tips():
    return render_template('storage_tips.html')

@app.route('/glass')
def go_glass():
    return render_template('glass.html')

@app.route('/whisky_note')
def go_whisky_note():
    return render_template('whisky_note.html')

@app.route('/whisky_tasting')
def go_whisky_tasting():
    return render_template('whisky_tasting.html')

@app.route('/classification_method')
def go_classification_method():
    return render_template('classification_method.html')

@app.route('/classification_flavor')
def go_classification_flavor():
    return render_template('classification_flavor.html')

@app.route('/whisky_snack', methods=['GET', 'POST'])
def go_whisky_snack():
    
    snack_results = None 
    selected_flavor_key = None

    if request.method == 'POST':
        selected_flavor_key = request.form['flavor']
        snack_results = whisky_snack.get(selected_flavor_key)
    return render_template('whisky_snack.html', 
                           results=snack_results, 
                           flavor_key=selected_flavor_key)

@app.route('/recommend', methods=['GET', 'POST'])
def go_whisky_recommend():

    results = []
    input_price = "" 
    input_type = "" 
    if request.method == 'POST':
        
        price_str = request.form.get('price')
        type_str = request.form.get('type')

        bool_price = bool(price_str) 
        bool_type = bool(type_str)

        min_price = 0
        max_price = 0

        if bool_price:
            try:
                price_num = int(price_str)
                min_price = price_num - 20000
                max_price = price_num + 20000
                input_price = price_str 
            except ValueError:
                bool_price = False
                input_price = ""  
        
        input_type = type_str

        if bool_price and bool_type:
            for w in whisky: 
                if (min_price <= w.price <= max_price) and (w.type == type_str):
                    results.append(w)
        
        elif bool_price and not bool_type:
            for w in whisky: 
                if min_price <= w.price <= max_price:
                    results.append(w)
        
        elif not bool_price and bool_type:
            for w in whisky: 
                if w.type == type_str:
                    results.append(w)

    return render_template('whisky_recommend.html', 
                           results=results,
                           input_price=input_price,
                           input_type=input_type)
if __name__ == '__main__':
    app.run(debug=True)