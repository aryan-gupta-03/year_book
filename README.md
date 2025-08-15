# Year Book - Class of 2025

A Flask web application for displaying and managing a class year book with student photos and quotes.

## Features

- 📸 Display student photos and information
- ✏️ Allow students to update their photos and quotes
- 📱 Responsive design for mobile and desktop
- 🔄 Real-time updates
- 📊 CSV-based data management

## Setup Instructions

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd year_book
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up data**
   - Place student images in `static/images/` folder
   - Create a `results.csv` file with columns: USN, Name, ImagePath, Quote
   - Add a `default.jpg` image for students without photos
   - Add a `group_photo.jpg` for the class group photo

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and go to `http://127.0.0.1:5000`

## File Structure

```
year_book/
├── app.py              # Main Flask application
├── script.py           # Web scraping script for data collection
├── results.csv         # Student data (not tracked by Git)
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
├── README.md          # This file
├── templates/         # HTML templates
│   ├── album.html     # Main year book page
│   └── update.html    # Update form page
└── static/           # Static files (not tracked by Git)
    ├── images/       # Student photos
    ├── uploads/      # User uploaded photos
    └── default.jpg   # Default profile image
```

## Usage

### Viewing the Year Book
- Visit the main page to see all students
- Browse through student photos and quotes
- View the class group photo

### Updating Student Information
- Click "Update Your Photo/Quote" link
- Select your USN from the dropdown
- Upload a new photo (optional)
- Add a personal quote (optional)
- Submit to update your information

## Data Management

The application uses a CSV file (`results.csv`) with the following structure:
- **USN**: Student identification number
- **Name**: Student's full name
- **ImagePath**: Path to student's photo
- **Quote**: Personal quote (optional)

## Development

### Adding New Features
1. Modify `app.py` for backend changes
2. Update templates in `templates/` folder
3. Test locally before committing

### Data Collection
Use `script.py` to scrape student data from external sources (requires manual CAPTCHA solving).

## Security Notes

- The application uses a simple secret key - change it for production
- File uploads are restricted to image files
- CSV data contains sensitive information - keep it secure

## License

This project is for educational purposes.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request 