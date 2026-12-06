# AI Usage

## Project

**Course:** SWE 573 – Software Development Practice  
**Project:** Indigenous Crafts  
**Student:** Şule Dilbaz  

---

## Purpose

AI tools were used as supporting tools during the analysis, design, development, debugging, testing, deployment and documentation of the Indigenous Crafts project.

AI-generated suggestions were not treated as final output automatically. Suggestions were reviewed, adapted to the project requirements and tested before being included in the implementation.

The student remained responsible for understanding, integrating, validating and defending all submitted work.

---

## AI Tool Used

### ChatGPT

ChatGPT was used throughout the project as a development and learning assistant.

The main areas of use are described below.

---

## 1. Requirements Analysis

### Task

AI was used to help interpret course notes, instructor feedback and elicitation findings and convert them into structured software requirements.

Examples include:

- identifying functional and non-functional requirements
- distinguishing mandatory and optional requirements
- identifying open requirement decisions
- organizing requirements around users, crafts, search, contribution and location
- identifying requirement gaps
- reviewing implemented and non-implemented requirements
- supporting requirement prioritization before milestone submissions

### Level of Reliance

Medium.

### Validation

The generated requirements were checked against:

- course notes
- instructor feedback
- milestone specifications
- wireframes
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
- end-to-end user scenarios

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
- CraftType
- Material
- Technique
- Tool
- Pattern
- Color

AI also helped reason about relationships such as:

- one user to many crafts
- one craft to many measurements
- one craft to many images
- many-to-many relationships between crafts and tags
- one craft to many craft components
- user-to-user following
- user-to-craft following
- hierarchical color relationships

### Level of Reliance

Medium.

### Validation

The proposed models were implemented using SQLAlchemy and tested against actual application scenarios.

The schema was adjusted when implementation showed that additional structure or relationships were necessary.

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
- edit own craft
- delete own craft
- user profiles
- profile About information
- follow and unfollow users
- follow and unfollow crafts
- followed users and followed crafts
- crafts from followed users
- similar craft recommendations
- REST API endpoint implementation

### Level of Reliance

Medium to high for code examples.

### Validation

All code was:

- reviewed before being added
- adapted to the existing project
- executed locally
- debugged when necessary
- validated through application behaviour
- checked against existing models and routes

Code suggestions that produced errors were modified before being retained.

---

## 5. Database Development

### Task

AI supported:

- initial SQLite setup
- SQLAlchemy model design
- PostgreSQL migration
- database relationships
- foreign keys
- many-to-many relationship tables
- database connection configuration
- Docker database configuration

### Level of Reliance

Medium.

### Validation

Database behaviour was validated through:

- SQLAlchemy queries
- application operations
- Flask shell commands
- Docker containers
- PostgreSQL persistence
- deployed application behaviour

---

## 6. Controlled Vocabularies

### Task

AI was used to help design and implement controlled vocabularies for craft data.

This included:

- Craft Type
- Material
- Technique
- Tool
- Pattern
- Color
- vocabulary definitions
- Add New behaviour
- vocabulary reuse in Craft Components
- color hierarchy concepts
- tooltip definitions

### Level of Reliance

Medium.

### Validation

Controlled vocabulary behaviour was tested through Create Craft, Edit Craft and Craft Detail workflows.

Generated suggestions were adapted to the existing database and form structure.

---

## 7. Docker and Containerization

### Task

AI was used to help prepare and troubleshoot:

- Dockerfile
- Docker Compose
- PostgreSQL container configuration
- application container configuration
- environment variables
- health checks
- startup dependencies
- container startup problems

### Level of Reliance

High during troubleshooting because containerization was a new area of development for the student.

### Validation

Commands and configuration were tested directly in the development environment.

The application was successfully run using Docker Compose and subsequently deployed.

---

## 8. Deployment

### Task

AI assisted with:

- Render configuration
- PostgreSQL environment variables
- Docker deployment
- Gunicorn setup
- deployment troubleshooting
- production configuration
- deployment verification

### Level of Reliance

Medium to high.

### Validation

Deployment instructions were validated against the actual public deployment.

The deployed application was manually tested through its public URL.

---

## 9. Geographic Information and Map Integration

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

## 10. Dynamic Craft Data Entry

### Task

AI supported the development of dynamic form elements including:

- multiple craft components
- multiple measurements
- tags
- measurement units
- multiple image URLs
- controlled vocabulary selections
- Add New vocabulary options

### Level of Reliance

Medium.

### Validation

The form behaviour was tested manually by creating and editing actual craft examples and checking the resulting Craft Detail pages.

---

## 11. Search Functionality

### Task

AI was used to improve the craft search functionality.

This included support for searching:

- craft name
- craft type
- culture
- location
- material
- pattern
- production method
- description
- tags
- craft component fields

AI also supported displaying component-level match information in search results.

### Level of Reliance

Medium.

### Validation

Search behaviour was tested using multiple query types and craft examples.

Results were checked against expected matching fields.

---

## 12. Following and Recommendation Features

### Task

AI supported the implementation of:

- Follow User
- Unfollow User
- Following list
- Crafts from followed users
- Follow Craft
- Unfollow Craft
- Followed Crafts
- Similar Crafts

Similar Crafts were implemented using craft type and shared tags as similarity criteria.

### Level of Reliance

Medium.

### Validation

Following and unfollowing behaviour was tested through multiple user and craft scenarios.

Similar craft results were checked through Craft Detail pages.

---

## 13. REST API and Swagger/OpenAPI

### Task

AI helped create and document the REST API using Flask-RESTX.

Representative endpoints include:

- `GET /api/crafts`
- `GET /api/crafts/<id>`
- `POST /api/crafts`

AI also supported:

- Swagger/OpenAPI documentation
- request and response structure
- endpoint descriptions
- API testing preparation

### Level of Reliance

Medium to high.

### Validation

The Swagger UI was opened locally and in the deployed system.

Representative endpoints were manually executed and their JSON responses were reviewed.

The deployed API documentation is available at:

`https://indigenous-crafts-r5lv.onrender.com/api/docs/`

---

## 14. Automated Testing

### Task

AI was used to help create and update pytest tests.

This included adapting tests when application behaviour changed, such as:

- registration redirect behaviour
- login redirect behaviour
- invalid password responses
- craft creation
- search
- craft detail behaviour

### Level of Reliance

Medium.

### Validation

The complete test suite was executed with:

```bash
pytest -v
```

The verified test results included:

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

All 8 tests passed at the time of validation.

---

## 15. Debugging

### Task

AI was used during debugging of issues such as:

- Python indentation errors
- Flask routing problems
- Jinja template syntax errors
- Bootstrap layout problems
- database connection errors
- SQLAlchemy relationship errors
- PostgreSQL startup timing
- Docker connectivity
- WSL integration
- Render deployment
- obsolete automated test expectations
- route registration problems
- template block placement
- image handling problems

### Level of Reliance

High for troubleshooting suggestions.

### Validation

Troubleshooting steps were applied incrementally and retained only when they resolved or clarified the actual problem.

Errors were reproduced and verified through logs and application behaviour.

---

## 16. UI and UX Development

### Task

AI supported UI and UX implementation and refinement, including:

- Bootstrap layout
- craft cards
- Craft Detail layout
- profile pages
- dynamic image fields
- Follow and Unfollow buttons
- Similar Crafts cards
- search result information
- form organization
- responsive layout corrections

### Level of Reliance

Medium.

### Validation

UI changes were tested directly in the browser on both local and deployed versions of the application.

Layout issues were corrected based on visual testing.

---

## 17. Documentation

### Task

AI assisted with drafting and structuring:

- requirements documentation
- user stories
- use cases
- architecture descriptions
- implementation explanations
- installation instructions
- milestone report content
- known limitations
- deployment documentation
- test documentation
- demonstration planning
- AI usage documentation
- code-freeze preparation
- final deliverable organization
- final report preparation

### Level of Reliance

Medium.

### Validation

Documentation was revised to reflect the actual repository and deployed system.

Features that were planned but not implemented were explicitly marked as incomplete or deferred.

---

## 18. Demo and Presentation Support

### Task

AI was used to support preparation of:

- demonstration flow
- feature ordering
- technical explanations
- possible defense questions
- project summaries
- final presentation preparation
- demonstration scenarios

### Level of Reliance

Medium.

### Validation

Demo content was based on functionality that was available in the deployed system.

The student reviewed the material and prepared to explain the implementation independently.

---

## 19. Examples of AI Output That Required Modification

AI-generated code was not always directly applicable.

Examples of modifications include:

- adapting generated routes to the existing Flask project structure
- correcting indentation and placement errors
- correcting Jinja block nesting
- adjusting Bootstrap column placement
- changing tests after authentication behaviour changed
- adapting Docker configuration to PostgreSQL readiness
- modifying authentication logic so that Create Craft requires a valid session
- preserving existing project model and field names
- adapting many-to-many relationships for user and craft following
- modifying Similar Crafts logic to use existing tags and craft types
- correcting multiple image form and display logic

This iterative process was also used as a learning mechanism to understand the behaviour of the generated code.

---

## 20. Deferred and Future Work

Not all discussed functionality was implemented.

The following items were intentionally left outside the final implemented scope:

- Report Craft functionality
- Community Stories functionality
- additional API test coverage
- additional automated test coverage
- further UI refinements

Report Craft is documented as not completed rather than being reported as implemented.

Community Stories is treated as a possible future enhancement rather than a completed requirement.

---

## 21. Third-Party Software and External Resources

The project uses third-party software and services including:

- Flask
- SQLAlchemy
- Flask-RESTX
- PostgreSQL
- Docker
- Gunicorn
- Bootstrap
- Leaflet
- OpenStreetMap
- Nominatim
- Render
- pytest

External libraries and services were used according to their available licenses and usage conditions.

Images and other content used for examples or demonstration purposes were selected from sources that allow appropriate use where applicable.

---

## 22. Final Validation Responsibility

AI-assisted output was used only as a development aid.

Final responsibility remained with the student for:

- understanding generated suggestions
- deciding whether suggestions matched the project requirements
- modifying generated code
- integrating code into the existing system
- executing commands
- debugging errors
- testing completed behaviour
- validating the deployed version
- documenting incomplete work accurately
- preparing the final submission
- defending the implementation

Any AI-generated suggestion that could not be understood, tested or successfully integrated was not treated as completed project work.

---

## Summary

AI was used extensively as a support tool throughout requirements analysis, design, implementation, debugging, testing, deployment and documentation.

Reliance was highest in unfamiliar technical areas such as Flask, SQLAlchemy, PostgreSQL, Docker, deployment and troubleshooting.

AI-generated output was reviewed, adapted and tested before being retained.

The final project decisions, implementation choices, validation, deployment and submission remained the responsibility of the student.