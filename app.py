import os
import csv
from datetime import datetime
from flask import Flask

app = Flask(__name__)

app.config['SECRET_KEY'] = 'swim-academy-92xk21'
app.config['DATA_FOLDER'] = os.path.join(app.root_path, 'data')
app.config['CSV_FILE'] = os.path.join(app.config['DATA_FOLDER'], 'auth.csv')

# Ensure data folder exists
os.makedirs(app.config['DATA_FOLDER'], exist_ok=True)


# INITIALIZE CSV FILE
def init_csv():
    if not os.path.exists(app.config['CSV_FILE']):
        with open(app.config['CSV_FILE'], 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'name', 'phone', 'age', 'preferred_batch', 'message', 'created_at'])
            writer.writeheader()


# INITIALIZE CSV
with app.app_context():
    init_csv()


# IMPORT ROUTES
from routes import *


# RUN APP
if __name__ == '__main__':
    app.run(debug=True)