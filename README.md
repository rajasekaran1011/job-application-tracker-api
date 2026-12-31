# Job Application Tracker API
A REST API for managing job applications and tracking their status.
## Tech Stack
- Python, FastAPI, Pydantic
- MySQL
- Swagger UI
## Features
- Create, view, update and delete applications
- Store application data in MySQL
- Validate API requests
- Test endpoints using Swagger UI
## Getting Started
- Install packages: pip install -r requirements.txt
- Configure your MySQL database and local .env file
- Run: uvicorn main:app --reload
- Open: http://127.0.0.1:8000/docs
## Author
Rajasekar B
## Search and Pagination
The API supports filtering applications by company name and status, with validated pagination for larger result sets.
| Parameter | Description | Default |
|---|---|---|
| company | Partial company-name match | None |
| status | Filter by application status | None |
| limit | Number of records (1-100) | 10 |
| offset | Number of records to skip | 0 |
### Example Requests
- `GET /applications?status=Applied`
- `GET /applications?company=Demo`
- `GET /applications?company=Demo&status=Interview`
- `GET /applications?limit=2&offset=0`
- `GET /applications?limit=2&offset=2`
### Testing and Validation
- CRUD operations tested using Swagger UI.
- Company search and status filtering tested locally.
- Pagination tested with consecutive result batches.
- Invalid pagination values rejected by FastAPI validation.
- Parameterized SQL used to handle query inputs safely.
