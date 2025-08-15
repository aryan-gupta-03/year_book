import os
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"

DATA_FILE = 'results.csv'
IMAGE_FOLDER = 'static/images'
UPLOAD_FOLDER = 'static/uploads'

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def load_data():
    df = pd.read_csv(DATA_FILE)
    # Add empty 'Quote' column if missing
    if 'Quote' not in df.columns:
        df['Quote'] = ""
    # Fix image paths by converting backslashes to forward slashes
    if 'ImagePath' in df.columns:
        df['ImagePath'] = df['ImagePath'].str.replace('\\', '/', regex=False)
    return df

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

@app.route('/')
def album():
    df = load_data()
    return render_template('album.html', students=df.to_dict(orient='records'))

@app.route('/update', methods=['GET', 'POST'])
def update():
    df = load_data()
    usns = df['USN'].tolist()
    if request.method == 'POST':
        usn = request.form['usn']
        quote = request.form['quote'].strip()
        # Update quote
        idx = df.index[df['USN'] == usn].tolist()
        if len(idx) == 0:
            flash('USN not found!', 'danger')
            return redirect(url_for('update'))
        idx = idx[0]
        # Handle photo upload
        uploaded_file = request.files.get('photo')
        if uploaded_file and uploaded_file.filename:
            photo_ext = uploaded_file.filename.split('.')[-1]
            new_filename = f"{usn}.{photo_ext}"
            path = os.path.join(UPLOAD_FOLDER, new_filename)
            uploaded_file.save(path)
            df.at[idx, 'ImagePath'] = f'uploads/{new_filename}'
        if quote:
            df.at[idx, 'Quote'] = quote
        save_data(df)
        flash('Your update was successful!', 'success')
        return redirect(url_for('album'))
    return render_template('update.html', usns=usns)

if __name__ == '__main__':
    app.run(debug=True)
