# QUERRA – Complaint Management System

**A Full-Stack Web-Based Complaint Management System**

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask-black.svg)](https://flask.palletsprojects.com/)
[![Database](https://img.shields.io/badge/Database-MySQL-orange.svg)](https://www.mysql.com/)
[![Deployment](https://img.shields.io/badge/Deployment-Render-purple.svg)](https://render.com/)

**Live Application:** https://querra-complaint-management-system-1.onrender.com/login

---

## 1. Introduction

Querra is a web-based Complaint Management System developed to streamline the process of submitting, tracking, managing, and resolving complaints through a centralized digital platform.

The system provides separate interfaces for users and administrators. Users can access the platform to raise and track complaints, while administrators can manage submitted complaints and monitor their progress.

The project demonstrates the application of full-stack web development, database management, software architecture, version control, and cloud deployment.

## 2. Problem Statement

Traditional complaint-handling processes may involve manual documentation, delayed communication, difficulty tracking complaint progress, and a lack of centralized information.

Querra addresses these challenges by providing a centralized system that organizes complaint-related information and supports a structured complaint management workflow.

## 3. Project Objectives

- Develop a centralized platform for complaint submission and management.
- Provide separate access for users and administrators.
- Enable organized storage and retrieval of complaint information.
- Support complaint tracking and status management.
- Improve the accessibility and organization of complaint records.
- Apply software engineering principles throughout development.

## 4. Functional Modules

### 4.1 User Module
- User registration and authentication.
- Complaint submission.
- Access to complaint-related information.
- Complaint status tracking.

### 4.2 Administrator Module
- Administrator authentication.
- Access to complaint management functionality.
- Management of submitted complaints.
- Updating complaint information and status.

### 4.3 Database Module
- Database connectivity and configuration.
- Storage and retrieval of application data.
- Management of user and complaint records.

*Note: Module descriptions should be aligned with the functionality implemented in the current source code.*

## 5. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python |
| Web Framework | Flask |
| Database | MySQL (Aiven Cloud) |
| Database Connector | `mysql-connector-python` |
| Version Control | Git |
| Source Code Hosting | GitHub |
| Application Hosting | Render |
| Database Hosting | Aiven |

## 6. System Architecture

Querra follows a layered web application architecture.

```text
+----------------------------+
|       USER / ADMIN         |
+----------------------------+
              |
              v
+----------------------------+
|     PRESENTATION LAYER     |
|      HTML, CSS, JavaScript |
+----------------------------+
              |
              v
+----------------------------+
|      APPLICATION LAYER     |
|        Python Flask        |
| Authentication & Complaint|
|         Management         |
+----------------------------+
              |
              v
+----------------------------+
|        DATA LAYER          |
|    Aiven MySQL Database    |
|       Database Storage     |
+----------------------------+
```

### Architecture Description

1. **Presentation Layer:** Provides the web interface through which users and administrators interact with the system.
2. **Application Layer:** Processes requests and implements the application's business logic using Flask.
3. **Data Layer:** Stores and retrieves application information through the Aiven MySQL database.

## 7. Repository Structure

```text
Querra-Complaint-Management-System/
│
├── backend/
│   ├── app.py
│   └── db_connect.py
│
├── frontend/
│
├── static/
│
├── requirements.txt
├── seed.sql
├── README.md
│
└── Additional utility files
```

## 8. Software Requirements

### Hardware Requirements
- Computer or laptop.
- Internet connection for cloud deployment and database access.

### Software Requirements
- Python 3.x.
- MySQL (Aiven Cloud).
- Git.
- Web browser.
- Code editor such as Visual Studio Code.

## 9. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/pranatiallurkar/Querra-Complaint-Management-System.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Querra-Complaint-Management-System
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Database Credentials

Set the following environment variables according to your Aiven MySQL configuration (SSL is enabled automatically by `mysql-connector-python`):

```env
DB_HOST=your_aiven_mysql_host
DB_PORT=your_aiven_mysql_port
DB_USER=your_aiven_mysql_user
DB_PASSWORD=your_aiven_mysql_password
DB_NAME=defaultdb
SECRET_KEY=your_optional_flask_secret_key
```

**Security Note:** Never upload actual database credentials, passwords, or secret configuration files to a public repository.

### Step 5: Run the Application

From the root directory:

```bash
python -m backend.app
```

For production deployment (e.g., on Render):

```bash
gunicorn backend.app:app
```

Open the local URL provided by Flask in your browser.

## 10. Database and Deployment

### Database

The application uses Aiven MySQL via `mysql-connector-python` with SSL enabled for persistent data storage. Database connection settings are managed strictly through environment variables.

### Deployment

The application is hosted on Render, and its database is hosted on Aiven.

**Deployment workflow:**

```text
GitHub Repository
       |
       v
   Render Build
       |
       v
 Flask Application
       |
       v
 Aiven MySQL Database
       |
       v
   Web Application
```

**Live URL:** https://querra-complaint-management-system.onrender.com/login

## 11. Software Engineering Practices

The project incorporates the following software engineering practices:

- **Agile Development:** Iterative development and improvement of application functionality.
- **Modular Design:** Separation of backend, frontend, and static resources.
- **Database Management:** Centralized relational data storage.
- **Version Control:** Git and GitHub for source code management and change tracking.
- **Configuration Management:** Environment variables for database configuration.
- **Deployment:** Cloud hosting for application accessibility.

## 12. Testing and Validation

The application should be validated through functional testing of its major workflows.

Suggested test areas include:

- User registration and login.
- Administrator authentication.
- Complaint submission.
- Complaint status tracking.
- Administrator complaint management.
- Database connectivity.
- Application availability after deployment.

*Record actual test cases and results separately in the project test documentation.*

## 13. Future Enhancements

Potential improvements include:

- Email and real-time notifications.
- Advanced complaint analytics and reporting.
- Complaint prioritization.
- Improved accessibility.
- More detailed audit trails.
- Automated testing and continuous integration.

## 14. Academic Information

**Project Name:** Querra – Complaint Management System

**Project Type:** Full-Stack Web Application

**Subject:** Software Engineering

**Project Work:** Continuous Comprehensive Assessment (CCA)

The project demonstrates the practical implementation of software engineering concepts through the development, documentation, version control, and deployment of a web-based application.

## 15. Developer

**Pranati Allurkar**
**Piyush Kumar**
GitHub Repository:  
https://github.com/pranatiallurkar/Querra-Complaint-Management-System

---

**QUERRA – Got an issue? We got you.**
