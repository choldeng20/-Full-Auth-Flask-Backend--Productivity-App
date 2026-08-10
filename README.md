# Productivity Tracker API

A secure Flask backend API for a user-owned notes resource with JWT authentication, built to support the provided frontend clients.

## Features

- User registration and login with secure password hashing
- JSON Web Token (JWT) authentication for protected routes
- User-owned notes resource with create, read, update, and delete actions
- Paginated note listing with page and per_page query parameters
- Access control so users can only manage their own notes

## Installation

1. Open a terminal in the project root:
   ```bash
   cd /path/to/flask-c10-summative-lab-sessions-and-jwt-clients/backend
   ```
2. Install dependencies with Pipenv:
   ```bash
   pipenv install
   ```
3. Create and seed the database:
   ```bash
   pipenv run python seed.py
   ```

## Run the API

From the `backend` directory, run:

```bash
pipenv run flask --app app run
```

Or run directly with Python:

```bash
pipenv run python app.py
```

The API will start at `http://127.0.0.1:5000` by default.

## Endpoints

### Authentication

- `POST /register`
  - Registers a new user.
  - Request body: `{ "username": "user", "email": "user@example.com", "password": "password" }`
  - Response: user data and access token.

- `POST /login`
  - Logs in an existing user.
  - Request body: `{ "username": "user", "password": "password" }`
  - Response: user data and access token.

- `GET /me`
  - Returns the authenticated user's profile.
  - Requires `Authorization: Bearer <token>` header.

### Notes Resource

- `GET /notes`
  - Returns a paginated list of the current user's notes.
  - Query parameters: `page` and `per_page`.
  - Requires authentication.

- `POST /notes`
  - Creates a new note for the authenticated user.
  - Request body: `{ "title": "My note", "content": "Note content", "mood": "productive" }`
  - Requires authentication.

- `PATCH /notes/<id>`
  - Updates an existing note owned by the authenticated user.
  - Request body may include `title`, `content`, and/or `mood`.
  - Requires authentication.

- `DELETE /notes/<id>`
  - Deletes a note owned by the authenticated user.
  - Requires authentication.

## Notes

- The backend uses JWT authentication, so the provided `client-with-jwt` frontend is the matching client.
- Use the `Authorization: Bearer <token>` header for protected note endpoints.
- Seed data includes example users: `demo`, `joy`, and `zane` with password `password`.
