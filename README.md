# 📱 Indian Smartphone Price Analysis API | FastAPI Project

**Project Level:** Beginner to Intermediate  
**Project Status:** Completed  
**Framework:** FastAPI  
**Programming Language:** Python  
**Data Storage:** CSV File using Pandas  
**Domain:** E-Commerce & Smartphone Analytics

---

## 📌 1. Project Overview

The **Indian Smartphone Price Analysis API** is a REST API project developed using Python and FastAPI.

This project provides API endpoints to retrieve, search, filter, add, update, and delete smartphone records.

The project uses a cleaned Indian smartphone dataset containing information about smartphone brands, models, RAM, storage, prices, displays, processors, warranties, and batteries.

It demonstrates practical knowledge of REST APIs, CRUD operations, Pydantic data validation, query parameters, path parameters, and exception handling.

---

## 🎯 2. Project Objectives

- **API Development:** Build REST APIs using FastAPI.
- **Data Retrieval:** Retrieve smartphone records from a CSV dataset.
- **Brand Search:** Search smartphones by brand.
- **Model Search:** Find smartphones using model names.
- **Price Filtering:** Filter smartphones based on minimum and maximum prices.
- **RAM & Storage Filtering:** Search smartphones by RAM and storage capacity.
- **CRUD Operations:** Add, retrieve, update, and delete smartphone records.
- **Data Validation:** Validate incoming data using Pydantic.
- **Exception Handling:** Handle invalid inputs and unexpected errors.

---

## 🛠️ 3. Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API development |
| Pandas | Data loading and manipulation |
| Pydantic | Input data validation |
| Uvicorn | Running the FastAPI application |
| CSV | Smartphone data storage |
| VS Code | Development environment |
| Swagger UI | API testing and documentation |
| GitHub | Project hosting and version control |

---

## 📚 4. Concepts Covered

- Introduction to FastAPI
- REST API Architecture
- HTTP Methods (GET, POST, PUT, DELETE)
- API Endpoints and Routes
- Path Parameters
- Query Parameters
- Pydantic Models
- Field Validation
- CRUD Operations
- Exception Handling
- HTTPException
- JSON Request and Response
- Pandas DataFrame Operations
- CSV File Handling
- Swagger UI Documentation

---

## 📂 5. Project Structure

```text
Indian-Smartphone-Price-Analysis-API/
│
├── main.py
│
├── Indian_Smartphone_Price_Analysis_Cleaned.csv
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

**File Description:**

| File | Description |
|---|---|
| main.py | Contains the FastAPI application and API endpoints |
| CSV Dataset | Contains cleaned smartphone records |
| requirements.txt | Contains the required Python packages |
| README.md | Project documentation |
| .gitignore | Specifies files excluded from GitHub |

---

## 📊 6. Dataset Description

**Dataset Name:** Indian Smartphone Price Analysis Cleaned Dataset

The dataset contains smartphone specifications and pricing information.

| Column Name | Description |
|---|---|
| Brand | Smartphone brand |
| Model | Smartphone model |
| RAM | RAM capacity |
| Color | Smartphone color |
| Storage | Internal storage capacity |
| Price | Smartphone price |
| Display | Display specifications |
| Processor | Processor information |
| Warranty | Warranty details |
| Battery | Battery capacity |

---

## ⚙️ 7. Project Setup

### Step 1: Install Python

Install Python on your system.

### Step 2: Create a Project Folder

```bash
mkdir Indian_Smartphone_FastAPI
cd Indian_Smartphone_FastAPI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 6: Run the FastAPI Application

```bash
uvicorn main:app --reload
```

---

## 🚀 8. API Documentation

After running the application, open Swagger UI:

**URL:** http://127.0.0.1:8000/docs

Swagger UI allows users to interact with and test all API endpoints.

---

## 🔗 9. API Endpoints

This project contains 10 API endpoints.

| No. | HTTP Method | Endpoint | Description |
|---|---|---|---|
| 1 | GET | `/` | Welcome message |
| 2 | GET | `/mobiles` | Retrieve all smartphones |
| 3 | GET | `/mobiles/brand` | Search smartphones by brand |
| 4 | GET | `/mobiles/model` | Search smartphones by model |
| 5 | GET | `/mobiles/price` | Filter smartphones by price |
| 6 | GET | `/mobiles/ram` | Filter smartphones by RAM |
| 7 | GET | `/mobiles/storage` | Filter smartphones by storage |
| 8 | POST | `/mobiles` | Add a new smartphone |
| 9 | PUT | `/mobiles/{mobile_id}` | Update smartphone details |
| 10 | DELETE | `/mobiles/{mobile_id}` | Delete a smartphone |

---

## 🔍 10. API Operations Explained

### 1. Home API

**Method:** GET  
**Endpoint:** `/`

Returns a welcome message.

### 2. Get All Smartphones

**Method:** GET  
**Endpoint:** `/mobiles`

Retrieves all smartphone records from the CSV dataset.

### 3. Search by Brand

**Method:** GET  
**Endpoint:** `/mobiles/brand`

Searches smartphones using their brand names.

**Example Query:**

```text
/mobiles/brand?brand=Samsung
```

### 4. Search by Model

**Method:** GET  
**Endpoint:** `/mobiles/model`

Searches smartphones using their model names.

### 5. Filter by Price

**Method:** GET  
**Endpoint:** `/mobiles/price`

Filters smartphones within a specified price range.

**Example Query:**

```text
/mobiles/price?min_price=10000&max_price=30000
```

### 6. Filter by RAM

**Method:** GET  
**Endpoint:** `/mobiles/ram`

Searches smartphones based on RAM capacity.

### 7. Filter by Storage

**Method:** GET  
**Endpoint:** `/mobiles/storage`

Searches smartphones based on internal storage capacity.

### 8. Add Smartphone

**Method:** POST  
**Endpoint:** `/mobiles`

Adds a new smartphone record to the dataset.

### 9. Update Smartphone

**Method:** PUT  
**Endpoint:** `/mobiles/{mobile_id}`

Updates the details of an existing smartphone record.

### 10. Delete Smartphone

**Method:** DELETE  
**Endpoint:** `/mobiles/{mobile_id}`

Deletes a smartphone record using its row-position ID.

---

## 📝 11. Pydantic Data Validation

Pydantic is used to validate the smartphone information received through POST and PUT requests.

Validation rules include:

- Brand cannot be empty.
- Model cannot be empty.
- RAM cannot be empty.
- Color cannot be empty.
- Storage cannot be empty.
- Price must be greater than zero.
- Display cannot be empty.
- Processor cannot be empty.
- Warranty cannot be empty.
- Battery cannot be empty.

---

## ⚠️ 12. Exception Handling

Exception handling is implemented using FastAPI's `HTTPException`.

The project handles:

- Invalid price ranges.
- Negative or zero prices.
- Empty search inputs.
- Smartphone records that cannot be found.
- Unexpected errors during add, update, and delete operations.

---

## 🧪 13. API Testing

All API endpoints were tested using Swagger UI.

Testing includes:

- Retrieving smartphone records.
- Searching by brand and model.
- Filtering by price, RAM, and storage.
- Adding new smartphone records.
- Updating smartphone details.
- Deleting smartphone records.
- Testing invalid inputs and error responses.

---

## 💡 14. Key Project Features

| Feature | Description |
|---|---|
| Data Retrieval | Fetch smartphone information |
| Search | Search by brand and model |
| Filtering | Filter by price, RAM, and storage |
| CRUD Operations | Create, read, update, and delete records |
| Validation | Validate data using Pydantic |
| Error Handling | Handle invalid inputs and errors |
| API Documentation | Interactive Swagger UI |

---

## 📈 15. Future Improvements

- Integrate MySQL or another database if required.
- Add smartphone search by additional specifications.
- Implement pagination for large datasets.
- Add authentication and authorization.
- Deploy the FastAPI application online.
- Add automated API testing.

---

## 👨‍💻 About the Project

This project demonstrates practical implementation of REST API development using Python and FastAPI. It helped develop an understanding of API architecture, CRUD operations, data validation, data handling, and API testing.

---

## 🌟 Support & Feedback

If you find this project useful:

- ⭐ Star this repository.
- 🍴 Fork the repository.
- 💬 Share your feedback and suggestions.
- 📢 Share it with other learners.

---

**Building APIs. Managing Data. Developing Practical Python Skills.**
