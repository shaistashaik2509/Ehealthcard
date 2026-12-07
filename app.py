from flask import Flask, request, render_template, session, redirect, url_for
import mysql.connector

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Database connection function
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='your_db_password',
        database='ehealth_db'
    )

# Home route
@app.route('/')
def index():
    return render_template('index.html')
# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')  # Get the role selected by the user

        # Define role-specific login logic
        if role == 'doctor' and username == 'doctor' and password == 'doctor_password':
            session['user_role'] = 'doctor'
            return redirect(url_for('doctor_dashboard'))
        elif role == 'nurse' and username == 'nurse' and password == 'nurse_password':
            session['user_role'] = 'nurse'
            return redirect(url_for('nurse_dashboard'))
        else:
            return render_template('login.html', error="Invalid credentials or role.")  # Display error

    return render_template('login.html')


# Doctor Dashboard
@app.route('/doctor_dashboard', methods=['GET', 'POST'])
def doctor_dashboard():
    if session.get('user_role') != 'doctor':
        return redirect(url_for('login'))

    if request.method == 'POST':
        rfid_uid = request.form.get('rfid_uid')
        selected_table = request.form.get('selected_table')

        try:
            db = get_db_connection()
            cursor = db.cursor()

            cursor.execute("SELECT patient_id FROM ehealth_db.patients WHERE rfid_uid = %s", (rfid_uid,))
            patient_id_result = cursor.fetchone()

            if patient_id_result:
                patient_id = patient_id_result[0]
                session['patient_id'] = patient_id

                cursor.execute(f"SELECT * FROM {selected_table} WHERE patient_id = %s", (patient_id,))
                result = cursor.fetchone()

                column_names = [desc[0] for desc in cursor.description]
                if result:
                    data = dict(zip(column_names, result))
                    return render_template('doctor_dashboard.html', data=data, table=selected_table)  # or 'nurse_dashboard.html'
                else:
                    return "No data found for the selected table."
            else:
                return "No patient found with this RFID UID."

        except mysql.connector.Error as err:
            return f"MySQL Error: {err}"

        finally:
            if 'db' in locals() and db.is_connected():
                cursor.close()
                db.close()

    return render_template('doctor_dashboard.html')

# Nurse Dashboard
@app.route('/nurse_dashboard', methods=['GET', 'POST'])
def nurse_dashboard():
    if session.get('user_role') != 'nurse':
        return redirect(url_for('login'))

    if request.method == 'POST':
        rfid_uid = request.form.get('rfid_uid')
        selected_table = request.form.get('selected_table')

        try:
            db = get_db_connection()
            cursor = db.cursor()

            cursor.execute("SELECT patient_id FROM ehealth_db.patients WHERE rfid_uid = %s", (rfid_uid,))
            patient_id_result = cursor.fetchone()

            if patient_id_result:
                patient_id = patient_id_result[0]
                session['patient_id'] = patient_id

                cursor.execute(f"SELECT * FROM {selected_table} WHERE patient_id = %s", (patient_id,))
                result = cursor.fetchone()

                column_names = [desc[0] for desc in cursor.description]
                if result:
                    data = dict(zip(column_names, result))
                    return render_template('nurse_dashboard.html', data=data, table=selected_table)
                else:
                    return "No data found for the selected table."
            else:
                return "No patient found with this RFID UID."

        except mysql.connector.Error as err:
            return f"MySQL Error: {err}"

        finally:
            if 'db' in locals() and db.is_connected():
                cursor.close()
                db.close()

    return render_template('nurse_dashboard.html')

# Patient Dashboard
@app.route('/patient_dashboard', methods=['GET', 'POST'])
def patient_dashboard():
    if request.method == 'POST':
        rfid_uid = request.form.get('rfid_uid')
        selected_table = request.form.get('selected_table')  # Add selected_table to form data

        try:
            db = get_db_connection()
            cursor = db.cursor()

            cursor.execute("SELECT patient_id FROM ehealth_db.patients WHERE rfid_uid = %s", (rfid_uid,))
            patient_id_result = cursor.fetchone()

            if patient_id_result:
                patient_id = patient_id_result[0]
                session['patient_id'] = patient_id

                # Check if a table is selected by the patient
                if selected_table:
                    cursor.execute(f"SELECT * FROM {selected_table} WHERE patient_id = %s", (patient_id,))
                    data = cursor.fetchone()

                    column_names = [desc[0] for desc in cursor.description]
                    if data:
                        data_dict = dict(zip(column_names, data))
                        return render_template('patient_dashboard.html', data=data_dict, table=selected_table)
                    else:
                        return f"No data found for this patient in the {selected_table} table."
                else:
                    cursor.execute("SELECT * FROM ehealth_db.patients WHERE patient_id = %s", (patient_id,))
                    patient_data = cursor.fetchone()
                    column_names = [desc[0] for desc in cursor.description]
                    data = dict(zip(column_names, patient_data))
                    return render_template('patient_dashboard.html', data=data)

            else:
                return "No patient found with this RFID UID."

        except mysql.connector.Error as err:
            return f"MySQL Error: {err}"
        finally:
            cursor.close()
            db.close()

    return render_template('patient_dashboard.html')


@app.route('/fetch_data', methods=['POST'])
def fetch_data():
    rfid_uid = request.form.get('rfid_uid')
    selected_table = request.form.get('selected_table')

    try:
        db = get_db_connection()
        cursor = db.cursor()

        # Find patient_id using RFID UID
        cursor.execute("SELECT patient_id FROM patients WHERE rfid_uid = %s", (rfid_uid,))
        patient_id_result = cursor.fetchone()

        if patient_id_result:
            patient_id = patient_id_result[0]

            # Fetch data from the selected table
            query = f"SELECT * FROM {selected_table} WHERE patient_id = %s"
            cursor.execute(query, (patient_id,))
            data = cursor.fetchone()
            column_names = [desc[0] for desc in cursor.description]

            if data:
                data_dict = dict(zip(column_names, data))  # Create a dictionary of column-value pairs
                return render_template('doctor_dashboard.html', data=data_dict, table=selected_table)
            else:
                return "No data found for this patient in the selected table.", 404
        else:
            return "No patient found with this RFID UID.", 404

    except mysql.connector.Error as err:
        return f"MySQL Error: {err}"
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()
@app.route('/update_data', methods=['POST'])
def update_data():
    table = request.form.get('table')
    data = {key: request.form.get(key) for key in request.form.keys() if key != 'table'}

    try:
        db = get_db_connection()
        cursor = db.cursor()

        # Prepare the SQL query to update the data
        set_clause = ", ".join([f"{key} = %s" for key in data.keys()])
        values = tuple(data.values())

        # Assuming each table has a "patient_id" column to identify which record to update
        query = f"UPDATE {table} SET {set_clause} WHERE patient_id = %s"
        cursor.execute(query, (*values, session.get('patient_id')))
        db.commit()

        return redirect(url_for('doctor_dashboard'))  # Redirect after successful update

    except mysql.connector.Error as err:
        return f"MySQL Error: {err}"
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()


# Feedback Submission
@app.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    patient_id = session.get('patient_id')
    doctor_name = request.form.get('doctor_name')
    rating = request.form.get('rating')
    review = request.form.get('review')

    try:
        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute(
            "INSERT INTO feedback (patient_id, doctor_name, rating, review) VALUES (%s, %s, %s, %s)",
            (patient_id, doctor_name, rating, review)
        )
        db.commit()
        return "Feedback submitted successfully!"

    except mysql.connector.Error as err:
        return f"MySQL Error: {err}"
    finally:
        cursor.close()
        db.close()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",  # Allows access from other devices on the network
        port=5000,       # Default port for Flask
        debug=True       # Enables debug mode for easier development
    )