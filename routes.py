from app import app
import csv
import os
from datetime import datetime
from flask import render_template, request, redirect, url_for, flash


# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# ABOUT PAGE
@app.route('/about')
def about():
    return render_template('about.html')


# INQUIRY FORM
@app.route('/inquiry', methods=['POST'])
def inquiry():

    print("\n===== FORM SUBMITTED =====")

    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    age = request.form.get('age', '').strip()
    preferred_batch = request.form.get('preferred_batch', '').strip()
    message = request.form.get('message', '').strip()

    print("Name:", name)
    print("Phone:", phone)
    print("Age:", age)
    print("Batch:", preferred_batch)
    print("Message:", message)

    try:
        age_value = int(age)
        
        # Get the next ID
        csv_file = app.config['CSV_FILE']
        max_id = 0
        
        if os.path.exists(csv_file):
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row and row.get('id'):
                        try:
                            max_id = max(max_id, int(row['id']))
                        except ValueError:
                            pass
        
        next_id = max_id + 1
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Write to CSV
        with open(csv_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'name', 'phone', 'age', 'preferred_batch', 'message', 'created_at'])
            writer.writerow({
                'id': next_id,
                'name': name,
                'phone': phone,
                'age': age_value,
                'preferred_batch': preferred_batch,
                'message': message,
                'created_at': created_at
            })

        print("✅ INQUIRY SAVED TO CSV")

    except Exception as e:
        print("❌ ERROR:", e)

    return redirect(url_for('home') + '#contact')