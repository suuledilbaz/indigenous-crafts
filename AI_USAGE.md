# AI Usage

## Project

**Course:** SWE 573 – Software Development Practice  
**Project:** Indigenous Crafts  
**Student:** Şule Dilbaz  

---

## Purpose

AI tools were used as supporting tools during the analysis, design, development, debugging, testing and documentation of the Indigenous Crafts project.

AI-generated suggestions were not treated as final output automatically. Suggestions were reviewed, adapted to the project requirements and tested before being included in the implementation.

---

## AI Tool Used

### ChatGPT

ChatGPT was used throughout the project as a development and learning assistant.

The main areas of use are described below.

---

## 1. Requirements Analysis

### Task

AI was used to help interpret course notes and convert elicitation findings into structured software requirements.

Examples include:

- identifying functional and non-functional requirements
- distinguishing mandatory and optional requirements
- identifying open requirement decisions
- organizing requirements around users, crafts, search, contribution and location
- identifying missing requirements such as reporting, similar crafts and user profiles

### Level of Reliance

Medium.

AI helped organize and clarify the requirements, but the final requirements were based on course notes and instructor feedback.

### Validation

The generated requirements were checked against:

- lecture notes
- instructor feedback
- milestone requirements
- the actual implemented system

Requirements that were not implemented were not reported as completed.

---

## 2. User Stories and Use Cases

### Task

AI was used to support the creation and refinement of:

- user stories
- acceptance criteria
- use cases
- alternative flows
- wireframe-to-requirement relationships

### Level of Reliance

Medium.

### Validation

User stories and use cases were reviewed against the elicited requirements and the expected craft-user workflows.

They were adjusted when implementation decisions changed.

---

## 3. Domain Modelling

### Task

AI helped discuss and refine the domain model.

Examples include:

- User
- Craft
- CraftImage
- Tag
- Measurement
- CraftPart

AI also helped reason about relationships such as:

- one user to many crafts
- one craft to many measurements
- one craft to many images
- many-to-many relationship between crafts and tags
- one craft to many craft components

### Level of Reliance

Medium.

### Validation

The proposed models were implemented using SQLAlchemy and tested against real craft examples.

The schema was adjusted when implementation showed that additional structure was necessary.

---

## 4. Flask Backend Development

### Task

AI was used to support Flask development, including:

- Flask application structure
- Blueprint routes
- registration
- login
- session handling
- logout
- craft creation
- craft listing
- craft search
- craft detail
- API endpoint implementation

### Level of Reliance

Medium to high for code examples.

### Validation

All code was:

- reviewed before being added
- adapted to the existing project
- executed locally
- debugged when necessary
- verified through application behaviour and automated tests

Code suggestions that produced errors were modified before being retained.

---

## 5. Database Development

### Task

AI supported:

- initial SQLite setup
- SQLAlchemy model design
- PostgreSQL migration
- database relationships
- database connection configuration
- Docker database configuration

### Level of Reliance

Medium.

### Validation

Database behaviour was validated through:

- SQLAlchemy queries
- application operations
- Docker containers
- PostgreSQL persistence
- deployed application behaviour

---

## 6. Docker and Containerization

### Task

AI was used to help prepare and troubleshoot:

- Dockerfile
- Docker Compose
- PostgreSQL container configuration
- application container configuration
- environment variables
- health checks
- container startup problems

### Level of Reliance

High during troubleshooting because containerization was a new area of development for the student.

### Validation

Commands and configuration were tested directly in the development environment.

The application was successfully run using Docker Compose and subsequently deployed.

---

## 7. Deployment

### Task

AI assisted with:

- Render configuration
- PostgreSQL environment variables
- Docker deployment
- Gunicorn setup
- deployment troubleshooting
- manual deployment workflow

### Level of Reliance

Medium to high.

### Validation

Deployment instructions were validated against the actual public deployment.

The deployed application was manually tested through its public URL.

---

## 8. Geographic Information and Map Integration

### Task

AI helped implement:

- Leaflet
- OpenStreetMap
- latitude and longitude storage
- map markers
- location selection
- Nominatim location search

### Level of Reliance

Medium.

### Validation

Location search and map interactions were tested in the application.

Coordinates generated from searches were checked through the map interface.

---

## 9. Dynamic Craft Data Entry

### Task

AI supported the development of dynamic form elements including:

- multiple craft components
- multiple measurements
- tags
- measurement units
- image URLs

### Level of Reliance

Medium.

### Validation

The form behaviour was tested manually by creating real craft examples and checking the resulting Craft Detail pages.

---

## 10. REST API and Swagger/OpenAPI

### Task

AI helped create the REST API and Swagger documentation using Flask-RESTX.

Representative endpoints include:

- `GET /api/crafts`
- `GET /api/crafts/<id>`
- `POST /api/crafts`

### Level of Reliance

Medium to high.

### Validation

The Swagger UI was opened locally and in the deployed system.

Representative endpoints were manually executed and their JSON responses were reviewed.

The deployed API documentation is available at:

`https://indigenous-crafts-r5lv.onrender.com/api/docs/`

---

## 11. Automated Testing

### Task

AI was used to help create and update pytest tests.

This included adapting tests when application behaviour changed, such as:

- registration redirect behaviour
- login redirect behaviour
- invalid password responses
- craft creation

### Level of Reliance

Medium.

### Validation

The complete test suite was executed with:

```bash
pytest -v
```

The current result is:

```text
tests/test_routes.py::test_home PASSED
tests/test_routes.py::test_register_user PASSED
tests/test_routes.py::test_duplicate_email PASSED
tests/test_routes.py::test_login_success PASSED
tests/test_routes.py::test_login_wrong_password PASSED
tests/test_routes.py::test_create_craft PASSED
tests/test_routes.py::test_search_craft PASSED
tests/test_routes.py::test_craft_detail_not_found PASSED
```

All 8 tests passed.

---

## 12. Debugging

### Task

AI was used during debugging of issues such as:

- Python indentation errors
- Flask routing problems
- database connection errors
- PostgreSQL startup timing
- Docker/Rancher Desktop connectivity
- WSL integration
- Render deployment
- obsolete automated test expectations

### Level of Reliance

High for troubleshooting suggestions.

### Validation

Troubleshooting steps were applied one at a time and retained only when they resolved or clarified the actual problem.

---

## 13. Documentation

### Task

AI assisted with drafting and structuring:

- requirements documentation
- architecture descriptions
- implementation explanations
- installation instructions
- milestone report content
- known limitations
- demonstration planning
- AI usage documentation

### Level of Reliance

Medium.

### Validation

Documentation was revised to reflect the actual repository and deployed system.

Features that were planned but not implemented were explicitly marked as partial or not started.

---

## 14. Examples of AI Output That Required Modification

AI-generated code was not always directly applicable.

Examples of modifications include:

- adapting generated routes to the existing Flask project structure
- correcting indentation and placement errors
- changing tests after authentication behaviour changed
- adapting Docker configuration to PostgreSQL readiness
- modifying authentication logic so that Create Craft requires a real session
- ensuring existing project model and field names were preserved

This iterative process was also used as a learning mechanism to understand the behaviour of the generated code.

---

## 15. Planned AI-Supported Work

Potential future AI-assisted work includes:

- controlled vocabulary implementation
- vocabulary definitions
- hierarchical color model
- similar craft recommendations
- report functionality
- profile functionality
- additional API tests
- UI refinement

Any future generated output will continue to be reviewed and tested before inclusion.

---

## Summary

AI was used extensively as a support tool, particularly for unfamiliar technical areas such as Flask development, Docker, PostgreSQL, deployment and API documentation.

The student remained responsible for:

- defining the project requirements
- selecting the final design
- integrating code into the repository
- executing commands
- debugging errors
- validating system behaviour
- testing the application
- deciding which generated suggestions to keep or reject

AI output was therefore used as development assistance rather than as an unverified substitute for implementation or understanding.