# Student Management System

Django + MySQL + HTML + CSS (no JavaScript). Features: signup/login (email or username),
dashboard, add/view/edit/delete students, search, pagination (5 per page), profile
update and password change.

The project also includes REST API endpoints for student CRUD operations, implemented
using Django's built-in tools without Django REST Framework (DRF).

## Technologies Used

- Python 3.10+
- Django
- MySQL 8.0+
- HTML and CSS
- REST APIs (Django views and Django ORM)
- Postman (API testing)

## Requirements

- Python 3.10+
- MySQL 8.0+ running locally

## Setup

1. **Create a virtual environment**
   ```
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # macOS / Linux
   ```

2. **Install requirements**
   ```
   pip install -r requirements.txt
   ```

3. **Configure MySQL**
   - Create the database: `mysql -u root -p < database_setup.sql`
   - Open `student_management_system/settings.py` and set `USER` and `PASSWORD`
     in `DATABASES` (or set env vars `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`).

4. **Run migrations**
   ```
   python manage.py migrate
   ```

5. **Create a superuser** (for /admin/)
   ```
   python manage.py createsuperuser
   ```

6. **(Optional) Load demo data** - creates user `demo` / `Demo@12345` and 8 students
   ```
   python manage.py seed_demo
   ```

7. **Start the development server**
   ```
   python manage.py runserver
   ```

   Open http://127.0.0.1:8000/

## REST API Endpoints

The Student Management System provides REST API endpoints to perform CRUD operations
on student records. These APIs are implemented without Django REST Framework (DRF),
using Django views, `JsonResponse`, and the Django ORM.

| HTTP Method | Endpoint | CRUD Operation | Description |
|---|---|---|---|
| GET | `/api/students/` | Read | Retrieve the student list |
| POST | `/api/students/create/` | Create | Add a new student |
| PUT | `/api/students/<student_id>/update/` | Update | Update an existing student's details |
| DELETE | `/api/students/<student_id>/delete/` | Delete | Delete a student record |

Replace `<student_id>` with the ID of the student you want to update or delete.

### Testing the APIs with Postman

1. Start the Django development server using `python manage.py runserver`.
2. Open Postman and enter the required API endpoint.
3. Select the HTTP method (GET, POST, PUT, or DELETE).
4. For POST and PUT requests, select **Body → raw → JSON** and provide the student data
   as a JSON object.
5. Click **Send** and check the response and HTTP status code.

### Example JSON Body

Use a JSON body like the following when creating a student with POST. Adjust the values
to match the fields and choices defined by the Student model.

```json
{
  "full_name": "Student Name",
  "roll_number": "CSE101",
  "email": "student@example.com",
  "phone_number": "9876543210",
  "course": "Computer Science",
  "year": "3rd Year",
  "address": "Visakhapatnam",
  "status": "active"
}
```

## Quick trial without MySQL

Set `USE_SQLITE=1` before the commands above (`set USE_SQLITE=1` on Windows CMD,
`export USE_SQLITE=1` on macOS/Linux) to use a local SQLite file instead.

## Run the tests

```
python manage.py test
```

## Pages

| URL | Page |
|-----|------|
| /signup/, /login/ | Authentication |
| /dashboard/ | Statistics + quick actions |
| /students/ | List, search, pagination |
| /students/add/ | Add student |
| /students/<id>/edit/ | Edit student |
| /students/<id>/delete/ | Delete confirmation |
| /profile/ | Profile + change password |
| /admin/ | Django admin |

## Notes

- "New Students" = added in the last 7 days.
- Logout is a POST form (CSRF-protected), so no JavaScript is needed.
- "Forgot password?" is a placeholder link.
- Change `SECRET_KEY` and set `DEBUG=0` before any real deployment.
- The API endpoints have been tested with Postman for GET, POST, PUT, and DELETE.
  Configure appropriate authentication, authorization, and CSRF protections before
  exposing the APIs in a production environment.
