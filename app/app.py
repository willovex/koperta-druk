from flask import Flask, render_template, request, jsonify
import json, os

app = Flask(__name__)
DATA_FILE = os.environ.get('DATA_FILE', '/data/settings.json')

DEFAULT = {
    'lines': [
        'Jan Kowalski',
        'ul. Przykładowa 1/2',
        '00-001 Warszawa',
        'POLSKA',
    ],
    'bold': [True, False, False, False],
    'preset': 'dl_left_bottom',
    'offset_x': 0,
    'offset_y': 0,
    'font_size': 10,
}

def load():
    try:
        with open(DATA_FILE, encoding='utf-8') as f:
            d = json.load(f)
            # back-fill any missing keys
            for k, v in DEFAULT.items():
                d.setdefault(k, v)
            return d
    except Exception:
        return dict(DEFAULT)

def save(data):
    os.makedirs(os.path.dirname(DATA_FILE) or '.', exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('index.html', settings_json=json.dumps(load(), ensure_ascii=False))

@app.route('/api/settings', methods=['GET'])
def get_settings():
    return jsonify(load())

@app.route('/api/settings', methods=['POST'])
def post_settings():
    save(request.get_json(force=True))
    return jsonify({'ok': True})

@app.route('/print')
def print_view():
    return render_template('print.html', settings=load())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7099, debug=False)
