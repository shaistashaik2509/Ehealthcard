from flask import Flask, request, jsonify

app = Flask(__name__)


# Home route (for testing)
@app.route('/')
def home():
    return "Welcome to the E-Health RFID Logger!"


# Debug route (for checking connectivity)
@app.route('/debug', methods=['POST'])
def debug():
    message = request.form.get('message', 'No message')
    print(f"Debug Message: {message}")
    return "OK"


# Endpoint to receive RFID data
@app.route('/fetch_data', methods=['POST'])
def fetch_data():
    rfid_uid = request.form.get('rfid_uid')
    selected_table = request.form.get('selected_table', 'unknown')

    if rfid_uid:
        print(f"Received RFID UID: {rfid_uid} for table: {selected_table}")
        # Simulate database insertion or processing
        return jsonify({"status": "success", "rfid_uid": rfid_uid, "table": selected_table})
    else:
        return jsonify({"status": "error", "message": "RFID UID not provided"}), 400


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
