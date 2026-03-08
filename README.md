# Student Report Card Generator

A modern web application for generating and managing student report cards with a beautiful UI and database persistence.

## Features

- 📝 **Student Report Generation**: Create report cards with marks in 5 subjects
- 🗄️ **Database Storage**: All reports are stored in SQLite database
- 📊 **View All Reports**: Browse and manage all stored student reports
- 🗑️ **Delete Reports**: Remove reports from the database
- ✅ **Input Validation**: Client and server-side validation (marks 0-100)
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations

## Subjects

- Mathematics
- Physics
- Chemistry
- English
- Hindi

## Grading System

- **A**: 90-100
- **B**: 75-89
- **C**: 60-74
- **D**: 50-59
- **Fail**: Below 50

## Installation

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   python app.py
   ```
4. **Open your browser** and go to `http://127.0.0.1:5000/`

## Project Structure

```
student-report-card/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── student_reports.db        # SQLite database (auto-created)
├── templates/               # HTML templates
│   ├── index.html          # Main form page
│   ├── report.html         # Report display page
│   ├── all_reports.html    # Reports listing page
│   ├── error.html          # Error page
│   └── dashboard.html      # Dashboard page
├── statistics/             # Static files
│   └── style.css          # CSS styles
└── README.md              # This file
```

## Database Schema

The application uses SQLite with the following table structure:

```sql
CREATE TABLE student_report (
    id INTEGER PRIMARY KEY,
    student_id VARCHAR(50) NOT NULL,
    name VARCHAR(100) NOT NULL,
    maths INTEGER NOT NULL,
    physics INTEGER NOT NULL,
    chemistry INTEGER NOT NULL,
    english INTEGER NOT NULL,
    hindi INTEGER NOT NULL,
    average FLOAT NOT NULL,
    grade VARCHAR(10) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLAlchemy with SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Modern CSS with gradients and animations

## API Endpoints

- `GET /` - Home page with report form
- `POST /report` - Generate and save report
- `GET /all-reports` - View all stored reports
- `POST /delete/<report_id>` - Delete a specific report

## Development

The application includes comprehensive input validation:

- **Client-side**: HTML5 form validation
- **Server-side**: Python validation with error messages
- **Database**: SQLAlchemy ORM for data persistence

## License

This project is open source and available under the MIT License.