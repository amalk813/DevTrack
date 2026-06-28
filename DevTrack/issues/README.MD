# DevTrack

DevTrack is a Django-based API for tracking issues and reporters, using a file-based storage system to persist data.

## 1. How to run the project

Ensure you have Python installed on your system.

1. **Navigate to the project root directory:**
   Open a terminal and go to the `DevTrack` folder where `manage.py` is located.

2. **Activate the virtual environment (Windows):**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies (if not already installed):**
   ```powershell
   pip install django djangorestframework
   ```

4. **Run the development server:**
   ```powershell
   python manage.py runserver
   ```
   The API will now be accessible locally (e.g., at `http://127.0.0.1:8000/`).

## 2. Endpoints Documentation

### Reporters API
- **`POST /api/reporters/`**
  - **Description**: Creates a new reporter.
  - **Payload**: JSON containing `id`, `name`, `email`, and `team`.
  - **Behavior**: Validates data, ensures `id` is unique, and saves the reporter to `data/reporters.json`.
- **`GET /api/reporters/`**
  - **Description**: Retrieves a list of all reporters or a specific reporter.
  - **Query Parameters**: 
    - `id` (optional): Retrieve a single reporter by their ID.
  - **Response**: Returns the reporter(s) data.

### Issues API
- **`POST /api/issues/`**
  - **Description**: Creates a new issue.
  - **Payload**: JSON containing `id`, `title`, `description`, `status` (open, in_progress, closed, resolved), `priority` (low, medium, high, critical), and `reporter_id`.
  - **Behavior**: Validates data, ensures `id` is unique, checks if `reporter_id` exists, and saves to `data/issues.json`.
- **`GET /api/issues/`**
  - **Description**: Retrieves a list of issues.
  - **Query Parameters**:
    - `id` (optional): Retrieve a single issue by its ID.
    - `status` (optional): Filter issues by their status (e.g., `open`).
  - **Response**: Returns the matching issue(s).

## 3. Design Decision

    To incorporate both creation, get all and get one into one function, instead of separate. This was done so that we can handle get one and get all together into a function.


## 4. Screenshots

### `POST /api/reporters/`
**Success (201 Created):**
(image-2.png)

**Failure (400 Bad Request - Validation Error or Duplicate ID):**
(image-3.png)

---

### `POST /api/issues/`
**Success (201 Created):**
(image.png)

**Failure (400 Bad Request - Title cannot be empty):**
(image-1.png)

---
