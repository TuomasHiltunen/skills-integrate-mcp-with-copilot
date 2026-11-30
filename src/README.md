# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Teacher-only signup and unregistration
- Public participant lists

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Run the application:

   ```
   python app.py
   ```

3. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/admin/login`                                                     | Verify teacher credentials using HTTP Basic authentication          |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up a student (teacher authentication required)                 |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Unregister a student (teacher authentication required)            |

## Teacher credentials

Teacher passwords are stored as salted PBKDF2 hashes in the local, ignored
`teachers.json` file; the password itself is never written to that file.
Add or update a teacher from the repository root:

```sh
python src/set_teacher_password.py teacher-username
```

The script prompts for a password without displaying it and creates
`teachers.json` if needed. The checked-in `teachers.example.json` shows its
format. The teacher signs in from the user icon in the top-right corner of the
page. Signing out clears the credentials from the browser; reloading the page
also signs out.

Use HTTPS when exposing the application beyond a trusted local development
environment because HTTP Basic credentials are sent with each teacher action.

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
