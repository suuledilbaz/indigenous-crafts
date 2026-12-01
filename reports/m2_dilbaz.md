# SWE573 – Software Development Practice  
# Milestone 2 Report – Indigenous Crafts

**Student:** Şule Dilbaz  
**Project:** Indigenous Crafts  
**Milestone:** Milestone 2  
**Release:** `0.2.0-beta`  
**Tag:** `milestone-2`

---

## 1. Project Overview

Indigenous Crafts is a web application designed for people who are interested in indigenous and traditional crafts.

The application allows users to explore craft records containing information such as:

- Craft name and type
- Culture / community
- Location
- Description
- Materials
- Production method
- Pattern
- Story / background
- Cultural information
- Distinguished features
- Measurements
- Tags
- Images
- Craft components

Anonymous users can browse and search crafts.

Registered users can log in and contribute new craft records.

The application also provides a REST API and Swagger documentation.

---

## 2. Main Features Implemented

The following main functionality has been implemented for Milestone 2.

### 2.1 User Registration and Authentication

Users can:

- Register with an email address and password
- Log in
- Log out
- Create a craft after authentication

Anonymous users can browse existing craft records without logging in.

---

### 2.2 Browse and Search Crafts

Users can browse existing crafts using the **Browse Crafts** page.

A basic search feature is currently available.

The current implementation performs a case-insensitive search using the craft name.

For example, searching for:

`rug`

can return crafts such as:

- Diné Handwoven Rug
- Zapotec Wool Rug

Advanced filtering by material, culture, location, technique, components and other domain attributes is planned as a future enhancement.

---

### 2.3 Create Craft

Authenticated users can create new craft records.

The Create Craft form currently supports:

- Craft name
- Craft type
- Culture / community
- Location
- Latitude
- Longitude
- Image URL
- Description
- Material
- Production method
- Pattern
- Story / background
- Cultural information
- Distinguished features
- Tags
- Measurements
- Multiple craft components

---

## 3. Craft Components

A craft can consist of multiple components.

Each component may have its own:

- Name
- Description
- Material
- Technique
- Tool
- Color
- Pattern

This structure allows the system to represent complex crafts more accurately.

For example, a craft may contain different components produced using different materials, techniques or tools.

The component structure also prepares the application for future advanced search functionality.

A future search implementation can distinguish between an attribute belonging directly to the craft and an attribute found inside one of its components.

---

## 4. Controlled Vocabulary

One of the main improvements introduced during Milestone 2 is controlled vocabulary management.

Instead of keeping every domain concept as unrestricted free text, reusable vocabulary records are maintained for important craft concepts.

The controlled vocabulary currently includes:

- Craft Types
- Materials
- Techniques
- Tools
- Patterns
- Colors

Each vocabulary item may also contain a definition.

Examples include:

- Material: Wool
- Technique: Weaving
- Tool: Loom
- Pattern: Geometric
- Color: Blue

This structure improves consistency and supports future domain-based searching and filtering.

---

## 5. User-Contributed Vocabulary

The application also supports user contribution to the vocabulary.

For selected fields, users can choose:

`+ Add New`

If the required value does not already exist, the user can provide:

- A new vocabulary name
- A short definition

The newly created vocabulary value is stored in the database and becomes reusable.

For example, a user may create a new material such as:

`Cedar Bark`

and provide its definition.

The value can then be reused by later craft records.

This approach provides a balance between controlled data and user contribution.

---

## 6. Vocabulary Definitions and Tooltips

Vocabulary definitions are displayed on the Craft Detail page using tooltips.

When the user moves the mouse over vocabulary terms, the corresponding definition can be displayed.

Definitions are currently supported for domain concepts such as:

- Craft Type
- Material
- Pattern
- Technique
- Tool
- Color

The same vocabulary definitions can also be used for individual craft components.

This makes the application more informative rather than functioning only as a catalog.

---

## 7. Color Hierarchy

Colors support a parent-child hierarchy.

For example:

```text
Blue
├── Baby Blue
├── Navy
└── Turquoise
```

This provides a more structured representation than storing all colors as unrelated text values.

The structure can later support more advanced filtering and domain classification.

---

## 8. Contributor Information

Each craft record is associated with the user who created it.

The Craft Detail page displays the contributor information.

This creates a direct relationship between:

- User
- Craft contribution

It also provides a basis for future user profile and contribution history functionality.

---

## 9. Location and Map Integration

Crafts can contain both textual and geographic location information.

The Create Craft form supports location searching using OpenStreetMap / Nominatim.

When a location is selected, latitude and longitude values are stored.

The Craft Detail page uses Leaflet and OpenStreetMap to display the craft location on a map.

This allows location information to be represented both as readable text and geographic coordinates.

---

## 10. Measurements

A craft can contain multiple measurements.

Each measurement contains:

- Measurement name
- Numeric value
- Unit

Example:

```text
Height: 25 cm
Width: 18 cm
```

Supported units currently include values such as:

- cm
- mm
- m
- inch
- g
- kg

---

## 11. Tags

Crafts can contain multiple tags.

Tags provide additional keywords describing a craft.

Example:

```text
weaving, wool, ceremonial, handmade
```

Tags are stored separately and associated with crafts using a many-to-many relationship.

---

## 12. REST API

A REST API was implemented using Flask-RESTX.

Swagger documentation is available for inspecting and testing the API.

Representative endpoints include:

### GET `/api/crafts`

Returns the list of crafts.

This endpoint can be accessed without authentication.

### GET `/api/crafts/<craft_id>`

Returns details of a specific craft.

This endpoint can also be accessed anonymously.

### POST `/api/crafts`

Creates a new craft using the REST API.

This operation requires an authenticated user session.

Swagger UI is available through the deployed application.

---

## 13. Database

The application uses SQLAlchemy as its ORM layer.

The deployed environment uses PostgreSQL.

The data model currently contains entities including:

- User
- Craft
- CraftImage
- CraftPart
- Tag
- Measurement
- CraftType
- Material
- Technique
- Tool
- Pattern
- Color

Relationships are used to represent craft components, images, measurements, tags and contributors.

---

## 14. Application Architecture

The application follows a simple web application architecture.

```text
Web Browser
     |
     v
Flask / Jinja2
     |
     v
Application Routes / REST API
     |
     v
SQLAlchemy ORM
     |
     v
PostgreSQL
```

The application also uses:

- Bootstrap for interface components
- Vanilla JavaScript for client-side interactions
- Leaflet for map visualization
- OpenStreetMap for geographic data
- Flask-RESTX for API documentation
- Docker for containerization
- Render for deployment

---

## 15. Docker and Deployment

The application is containerized using Docker.

The local development environment contains:

- Flask web application container
- PostgreSQL database container

The environment can be started using:

```bash
docker compose up --build
```

The deployed application is hosted on Render.

The production environment also uses PostgreSQL.

---

## 16. Testing

Automated route tests were implemented using pytest.

The test suite currently contains eight tests.

The following areas are tested:

1. Home page
2. User registration
3. Duplicate email registration
4. Successful login
5. Incorrect password
6. Craft creation
7. Craft search
8. Craft detail not found

Latest test result:

```text
8 passed
```

These tests validate major application routes and basic application behavior.

---

## 17. Requirement Status

| Requirement | Status | Notes |
|---|---|---|
| Browse crafts without registration | Implemented | Anonymous access is supported |
| Search crafts | Implemented | Basic craft-name search |
| User registration | Implemented | Email and password |
| User login/logout | Implemented | Session-based authentication |
| Create craft | Implemented | Authentication required |
| Multiple images | Partially Implemented | Data model supports images; current form uses image URL |
| Craft description | Implemented |  |
| Craft story | Implemented | Separate from description |
| Cultural information | Implemented |  |
| Material information | Implemented | Controlled vocabulary |
| Production method | Implemented |  |
| Location | Implemented | Text + latitude/longitude |
| Map visualization | Implemented | Leaflet/OpenStreetMap |
| Measurements | Implemented | Multiple measurements supported |
| Tags | Implemented | Many-to-many relationship |
| Multiple craft components | Implemented | CraftPart structure |
| Component material | Implemented |  |
| Component technique | Implemented |  |
| Component tool | Implemented |  |
| Component color | Implemented |  |
| Component pattern | Implemented |  |
| Controlled vocabulary | Implemented | Reusable domain values |
| Vocabulary definitions | Implemented | Definitions displayed through tooltips |
| User-added vocabulary values | Implemented | Add New support for selected fields |
| Color hierarchy | Implemented | Parent-child colors |
| Contributor information | Implemented | Craft linked to user |
| REST API | Implemented | Flask-RESTX |
| Swagger documentation | Implemented | Available online |
| PostgreSQL | Implemented | Used in deployment |
| Docker | Implemented | Web + DB configuration |
| Deployment | Implemented | Render |
| Advanced search | Planned | Future milestone |
| Search component attributes | Planned | Future milestone |
| Similar crafts | Planned | Future milestone |
| Follow craft | Planned | Future milestone |
| Follow user | Planned | Future milestone |
| User profile | Planned | Future milestone |
| Report craft | Planned | Future milestone |

---

## 18. Changes Since Milestone 1

Major changes and improvements since the earlier stage of the project include:

- PostgreSQL integration
- Docker containerization
- Production deployment
- User authentication
- Craft creation
- Multiple craft components
- Tags
- Measurements
- Map and geographic coordinates
- REST API
- Swagger API documentation
- Automated pytest tests
- Controlled vocabulary tables
- Vocabulary definitions
- User-contributed vocabulary values
- Color hierarchy
- Contributor information
- Definition tooltips on craft details

These changes moved the project from an initial prototype toward a functional deployable web application.

---

## 19. Future Improvements

The following features are planned for future iterations.

### Advanced Search

Search will be extended beyond craft names.

Possible filters include:

- Craft type
- Material
- Culture
- Location
- Technique
- Tool
- Color
- Pattern
- Tags
- Component attributes

If a search result is produced because of a component attribute, the interface can display information such as:

```text
Match found in component: Wooden Face
Technique: Carving
```

This will allow users to understand why a particular craft was returned.

### Similar Crafts

Crafts may later be compared using shared domain attributes such as:

- Material
- Technique
- Pattern
- Culture
- Location
- Tags

### User Profiles

Future user profiles may display:

- About information
- Crafts contributed by the user
- Followed crafts
- Followed users

### Following

Users may later be able to follow:

- Crafts
- Other users

### Reporting

A future reporting mechanism may allow users to report inappropriate or incorrect craft records.

---

## 20. Individual Contribution

This is an individual project.

I performed the complete implementation work including:

- Requirements analysis
- User story and use case preparation
- Data modeling
- Flask backend development
- SQLAlchemy models
- PostgreSQL integration
- Frontend development
- Bootstrap-based interface
- Authentication
- Craft creation functionality
- Craft component modeling
- Map integration
- REST API development
- Swagger documentation
- Controlled vocabulary design
- Testing
- Docker configuration
- Git/GitHub version control
- Render deployment
- Documentation

---

## 21. AI Usage

AI tools were used as development support during the project.

AI assistance was used for activities including:

- Discussing requirement interpretations
- Explaining Flask, SQLAlchemy, PostgreSQL and Docker concepts
- Debugging development errors
- Reviewing code
- Suggesting implementation approaches
- Improving documentation structure
- Preparing test and API examples

The implementation was reviewed, executed, tested and integrated into the project repository by the student.

Additional details are provided in the repository's `AI_USAGE.md` file.

---

# 22. Project Links

## GitHub Repository

https://github.com/suuledilbaz/indigenous-crafts

## Deployed Application

https://indigenous-crafts-r5lv.onrender.com/

## API / Swagger Documentation

https://indigenous-crafts-r5lv.onrender.com/api/docs/

## Milestone 2 Release

https://github.com/suuledilbaz/indigenous-crafts/releases/tag/milestone-2

**Release:** `0.2.0-beta`  
**Tag:** `milestone-2`

## Demo Video

https://screenapp.io/app/share/9XptDJgaOn8RA8xnnW6-NZ_Q

## Test Credentials

**Email:** `suule@gmail.com`  
**Password:** `Password!`

---

# 23. Milestone 2 Summary

Milestone 2 resulted in a functional and deployed version of Indigenous Crafts.

The application now supports browsing, searching, authentication, craft contribution, structured craft components, geographic information, controlled vocabularies, definitions, tags, measurements and REST API access.

The application is containerized with Docker, deployed on Render and backed by PostgreSQL.

The next iteration will focus primarily on improving discovery functionality through advanced search, component-level search, similar crafts and additional user interaction features.