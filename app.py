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
    # Filter out students without photos or with empty ImagePath
    students_with_photos = []
    for student in df.to_dict(orient='records'):
        image_path = student.get('ImagePath')
        # Check if ImagePath exists, is not NaN, and is not empty
        if (image_path and 
            str(image_path) != 'nan' and 
            str(image_path).strip() and 
            str(image_path) != 'None'):
            students_with_photos.append(student)
    
    # Pagination: 12 students per page (3 rows x 4 columns)
    page = request.args.get('page', 1, type=int)
    per_page = 12
    total_students = len(students_with_photos)
    total_pages = (total_students + per_page - 1) // per_page
    
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    current_page_students = students_with_photos[start_idx:end_idx]
    
    return render_template('album.html', 
                         students=current_page_students,
                         current_page=page,
                         total_pages=total_pages,
                         total_students=total_students)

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
