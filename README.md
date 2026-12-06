# Indigenous Crafts

## Project Description

Indigenous Crafts is a domain-specific web application for discovering, sharing, documenting and exploring indigenous crafts.

The system allows users to browse crafts, search by multiple craft-related attributes, view detailed craft information, contribute new crafts, manage their own contributions, follow crafts and users, and explore similar crafts.

The application was developed for the SWE 573 – Software Development Practice course.

---

## Main Features

- User registration and login
- Anonymous craft browsing and search
- Craft creation
- Edit and delete own crafts
- Craft detail pages
- Multiple images per craft
- Tags and measurements
- Craft components
- Controlled vocabularies for:
  - Craft Type
  - Material
  - Technique
  - Tool
  - Pattern
  - Color
- Vocabulary definitions and tooltip support
- Location selection using Leaflet and OpenStreetMap
- Latitude and longitude storage
- Advanced craft search
- Component-level search matching
- User profiles
- User About information
- Follow and unfollow users
- Follow and unfollow crafts
- Followed Crafts view
- Crafts from followed users
- Similar Crafts based on craft type and shared tags
- REST API
- Swagger / OpenAPI documentation
- Dockerized application
- PostgreSQL database
- Public deployment on Render

---

## Technologies

### Backend

- Python
- Flask
- Flask-SQLAlchemy
- Flask-RESTX
- Gunicorn

### Database

- PostgreSQL
- SQLite was used during early development

### Frontend

- HTML
- Jinja2
- Bootstrap
- JavaScript

### Map and Location

- Leaflet
- OpenStreetMap
- Nominatim

### Testing

- pytest

### Containerization and Deployment

- Docker
- Docker Compose
- Render

---

## System Requirements

To run the project locally using Docker, the following are required:

- Git
- Docker Desktop
- Docker Compose

Docker Desktop must be running before starting the application.

For non-Docker local development, Python and PostgreSQL are also required.

---

## Installation with Docker

### 1. Clone the repository

```bash
git clone https://github.com/suuledilbaz/indigenous-crafts.git
```

### 2. Enter the project directory

```bash
cd indigenous-crafts
```

### 3. Build and start the containers

```bash
docker compose up --build
```

Docker Compose starts:

- the Flask web application
- the PostgreSQL database

### 4. Open the application

After the containers start successfully, open:

```text
http://127.0.0.1:5000
```

or:

```text
http://localhost:5000
```

---

## Stopping the Application

To stop the containers:

```bash
docker compose down
```

To rebuild after changes:

```bash
docker compose down
docker compose up --build
```

---

## Docker Services

The project uses two primary Docker services:

- `web` – Flask application
- `db` – PostgreSQL database

To check running services:

```bash
docker compose ps
```

To open the Flask shell inside the web container:

```bash
docker compose exec web flask shell
```

---

## Database

The production and Dockerized development environment use PostgreSQL.

Database tables are managed using SQLAlchemy models.

The application contains models for entities including:

- User
- Craft
- CraftImage
- Tag
- Measurement
- CraftPart
- CraftType
- Material
- Technique
- Tool
- Pattern
- Color

The application also uses many-to-many relationships for:

- user following
- craft following
- craft tags

---

## Running Tests

The project uses pytest.

To run the test suite:

```bash
pytest -v
```

The verified automated test suite includes tests for:

- home page
- registration
- duplicate email handling
- successful login
- invalid password handling
- craft creation
- craft search
- craft detail not found behaviour

At the latest verified run, all 8 automated tests passed.

---

## Public Deployment

The application is publicly deployed at:

https://indigenous-crafts-r5lv.onrender.com/

---

## API Documentation

Live Swagger / OpenAPI documentation is available at:

https://indigenous-crafts-r5lv.onrender.com/api/docs/

Representative API endpoints include:

```text
GET /api/crafts
GET /api/crafts/<id>
POST /api/crafts
```

The Swagger documentation should be used for the final list and structure of available endpoints.

---

## Test Credentials

The following account can be used for testing the deployed system:

```text
Email: suule@gmail.com
Password: Password!
```

---

## Repository Structure

```text
indigenous-crafts/
│
├── .github/
├── deliverables/
├── docs/
├── reports/
├── static/
├── storage/
├── templates/
├── tests/
│
├── app.py
├── routes.py
├── api.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── ...
```

---

## Final Deliverables

Final milestone material is stored under:

```text
deliverables/
```

This includes the final AI usage declaration and will include the final report and related final milestone documentation.

A GitHub Wiki page named **Final Deliverables** provides links to the final project deliverables.

---

## AI Usage

AI-assisted development is documented in:

```text
deliverables/AI_USAGE.md
```

The document describes:

- the AI tool used
- the tasks for which AI was used
- the level of reliance
- how generated output was validated or modified

---

## Known Limitations and Deferred Work

The following functionality was not completed for the final code-freeze version:

- Report Craft

Report Craft is treated as deferred functionality and is not reported as completed.

Community Stories was discussed as a possible future enhancement but is not part of the implemented final scope.

Additional automated and API test coverage may also be added in future versions.

---

## Project Status

The project has reached the final milestone code-freeze stage.

The final milestone pre-release is tagged:

```text
v0.9
```

The `v0.9` version represents the deployed final milestone pre-release on the `main` branch.

---

## Course

**Course:** SWE 573 – Software Development Practice  
**Project:** Indigenous Crafts  
**Student:** Şule Dilbaz