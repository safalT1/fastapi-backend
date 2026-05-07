# FastAPI Learning Journey

Welcome to my FastAPI learning journey! This repository documents my exploration and practice with FastAPI, a modern, fast (high-performance) web framework for building APIs with Python 3.7+.

## Project Overview
This repository contains various projects, examples, and exercises that I worked on while learning FastAPI. It is structured to help others follow along and learn FastAPI step-by-step.

## Folder Structure
Here is an overview of the directory structure:

```
async_sync/
    app.py
    Async.py
    bgtask.py
    file.py
    middleware.py
    streamimg.py
    Sync.py
book-api/
    book.py
    requirements.txt
    Phase1_fastAPI_core/
        A_syntax.py
        B_pathparameters.py
        ...
fastapi_mysql_project/
    alembic.ini
    database.py
    dependencies.py
    main.py
    models.py
    requirements.txt
    schemas.py
project/
    alembic.ini
    database.py
    dependencies.py
    main.py
    models.py
    requirements.txt
    schemas.py
project_auth/
    database.py
    dependencies.py
    main.py
    auth/
        jwt.py
        security.py
    models/
        user.py
    routers/
        auth.py
    schemas/
        user.py
```

## Technologies Used
- **FastAPI**: A modern web framework for building APIs.
- **Python**: The programming language used for all projects.
- **Alembic**: For database migrations.
- **SQLAlchemy**: For database interactions.

## Setup Instructions
To set up the project locally, follow these steps:

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/fastapi-learning-journey.git
   ```

2. Navigate to the project directory:
   ```bash
   cd fastapi-learning-journey
   ```

3. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the FastAPI application:
   ```bash
   uvicorn main:app --reload
   ```

## Learning Highlights
This repository covers the following topics:

- FastAPI Basics
- Path Parameters and Query Parameters
- Request and Response Models
- Dependency Injection
- Database Integration with SQLAlchemy
- Authentication and Authorization
- Async and Sync Programming
- Middleware and Background Tasks
- REST API Design Principles

## How to Contribute
If you'd like to contribute to this repository, feel free to fork the project and submit a pull request. Contributions are welcome!

## License
This project is licensed under the MIT License. See the LICENSE file for details.

---

Happy learning and coding with FastAPI!