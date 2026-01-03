from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

def get_current_rates():
    """실시간 환율 정보 가져오기"""
    try:
        response = requests.get('https://api.exchangerate-api.com/v4/latest/KRW', timeout=5)
        data = response.json()
        
        usd_rate = 1 / data['rates']['USD']
        jpy_rate = 100 / data['rates']['JPY']
        cny_rate = 1 / data['rates']['CNY']
        
        return {
            'success': True,
            'usd': round(usd_rate, 2),
            'jpy': round(jpy_rate, 2),
            'cny': round(cny_rate, 2)
        }
    except:
        return {
            'success': False,
            'usd': 0,
            'jpy': 0,
            'cny': 0
        }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/rates')
def get_rates():
    """실시간 환율 API"""
    return jsonify(get_current_rates())

@app.route('/api/convert')
def convert():
    """환율 변환 API"""
    from flask import request
    
    currency = request.args.get('currency', 'usd')
    direction = request.args.get('direction', 'krw_to_foreign')
    amount = float(request.args.get('amount', 0))
    rate = float(request.args.get('rate', 0))
    
    if currency == 'jpy':
        currency_unit = 100
    else:
        currency_unit = 1
    
    if direction == 'krw_to_foreign':
        result = amount / rate * currency_unit
    else:
        result = amount * rate / currency_unit
    
    return jsonify({
        'result': round(result, 2 if currency == 'usd' else 0)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
