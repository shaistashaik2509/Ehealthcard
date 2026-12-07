# E-Health Data Logger Using RFID

A patient information management system that lets patients and hospital staff access medical records instantly with an **RFID eHealth card** or a **fingerprint**, with no need for paper files.

> IoT course project, Department of ECE, SRM University AP (November 2024).

## Overview

Managing patient records with physical files is slow and inconvenient. In this system, each patient has an RFID-enabled eHealth card with a unique ID. Scanning the card, or using the fingerprint sensor, retrieves the patient's details from a central database. Patients can also leave feedback about their doctor after a visit.

## Features

- **RFID access.** Scan the eHealth card to pull up a patient's record.
- **Fingerprint authentication.** A secure alternative to the card.
- **Patient records.** Personal details, medical history, prescriptions and appointments.
- **Feedback system.** Patients rate and review their doctor after a visit.
- **Role-based dashboards.** Separate views for patients and for doctors and nurses.
- **Secure login.** Only authorised users can access data.

## Database

MySQL tables:
- **Patients:** personal details and RFID card ID
- **Health Records:** medical history and prescriptions
- **Appointments:** upcoming and past visits
- **Feedback:** patient feedback about doctors

## Tech Stack

- **Hardware:** RFID reader and cards, fingerprint sensor
- **Backend:** Python (Flask)
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript

## Project Structure

```
app.py            Main Flask application
dbconnection.py   Database connection
templates/        HTML pages (login, dashboards)
static/           CSS and other static files
```

## Getting Started

1. Install Python and MySQL.
2. Create the database and tables in MySQL.
3. Open `dbconnection.py` and enter your own database username and password.
4. Install Flask and the MySQL connector:
   ```bash
   pip install flask mysql-connector-python
   ```
5. Run the app:
   ```bash
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.

## Advantages

- **Convenience:** no need to carry physical files
- **Efficiency:** doctors get instant access to patient data
- **Security:** access only through RFID card or fingerprint
- **Better care:** patient feedback helps improve services

## Team

Manideep, Sathvik, Sravya, Shaista and Khasim (SRM University AP)
