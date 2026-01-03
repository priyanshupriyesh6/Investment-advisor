from flask import Flask, request, jsonify, send_from_directory
from investment import compute_investment_plan
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


# Serve frontend files from the `frontend/` folder so the app and UI share origin
@app.route('/')
def root_index():
    return send_from_directory('frontend', 'index.html')


@app.route('/<path:filename>')
def frontend_files(filename):
    # Serve static files (css, js, images) from the frontend folder
    return send_from_directory('frontend', filename)


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'time': __import__('datetime').datetime.now().isoformat()})


@app.route('/plan', methods=['POST'])
def plan():
    """Accepts JSON: { years, risk_profile, details }

    details should include `method` and depending on method either `amount` or
    `monthly_investment` (+ optionally `annual_increment_percent`).
    """
    data = request.get_json() or {}
    years = int(data.get('years', 1))
    risk = data.get('risk_profile', 'MODERATE').strip().upper()
    details = data.get('details', {})

    # Basic validation
    if risk not in ['CONSERVATIVE', 'MODERATE', 'AGGRESSIVE']:
        return jsonify({'error': 'Invalid risk_profile'}), 400

    if 'method' not in details:
        return jsonify({'error': 'details.method is required'}), 400

    plan = compute_investment_plan(years, risk, details)
    return jsonify(plan)


if __name__ == '__main__':
    # For simple local deployment
    app.run(host='0.0.0.0', port=5000, debug=True)
