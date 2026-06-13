# AI-Based Travel Recommendation System for Indian Tourism - Setup Guide

This guide will walk you through setting up and running the AI-Powered Travel Recommendation System. This project uses Python, Flask, MySQL, Pandas, NumPy, and Scikit-Learn for the backend and Bootstrap 5, HTML, CSS, and JavaScript for the frontend.

## Table of Contents
1.  [Prerequisites](#prerequisites)
2.  [Project Structure](#project-structure)
3.  [Setup Instructions](#setup-instructions)
    *   [Clone the Repository](#clone-the-repository)
    *   [Create a Virtual Environment](#create-a-virtual-environment)
    *   [Install Dependencies](#install-dependencies)
    *   [Database Setup (MySQL)](#database-setup-mysql)
    *   [Configuration](#configuration)
    *   [Initialize Database with Data](#initialize-database-with-data)
4.  [Running the Application](#running-the-application)
5.  [Accessing the Admin Panel](#accessing-the-admin-panel)
6.  [Troubleshooting](#troubleshooting)

## 1. Prerequisites
Before you begin, ensure you have the following installed:
*   **Python 3.10+**: [Download Python](https://www.python.org/downloads/)
*   **pip**: Python package installer (usually comes with Python)
*   **MySQL Server**: [Download MySQL Community Server](https://dev.mysql.com/downloads/mysql/)
*   **Git** (optional, for cloning the repository): [Download Git](https://git-scm.com/downloads)

## 2. Project Structure
```
travel_recommendation_system/
├── app.py
├── config.py
├── models.py
├── recommendation_engine.py
├── dataset_loader.py
├── database.sql
├── requirements.txt
│
├── dataset/
│   └── indian_tourism.csv
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── recommend.html
│   ├── results.html
│   ├── destination.html
│   ├── favorites.html
│   ├── history.html
│   └── admin.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
└── SETUP_GUIDE.md
```

## 3. Setup Instructions

### Clone the Repository
If you received the project as a Git repository, clone it using:
```bash
git clone <repository_url>
cd travel_recommendation_system
```
Otherwise, navigate to the `travel_recommendation_system` directory.

### Create a Virtual Environment
It's recommended to use a virtual environment to manage project dependencies.
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
```

### Install Dependencies
Install all required Python packages using pip:
```bash
pip install -r requirements.txt
```

### Database Setup (MySQL)
1.  **Start your MySQL Server.**
2.  **Log in to MySQL** as a user with administrative privileges (e.g., `root`).
    ```bash
mysql -u root -p
```
3.  **Execute the `database.sql` script** to create the database and tables. Replace `your_mysql_password` with your actual MySQL root password.
    ```bash
source database.sql;
```
    Alternatively, you can copy-paste the content of `database.sql` into your MySQL client.

4.  **Create a MySQL user** for the application (optional but recommended for security).
    ```sql
CREATE USER 'flaskuser'@'localhost' IDENTIFIED BY 'flaskpassword';
GRANT ALL PRIVILEGES ON indian_tourism_db.* TO 'flaskuser'@'localhost';
FLUSH PRIVILEGES;
EXIT;
    ```

### Configuration
Create a `.env` file in the `travel_recommendation_system` directory with the following content. Replace `your_secret_key` and `your_mysql_password` with your actual values.

```
SECRET_KEY=your_secret_key
DATABASE_URL=mysql+pymysql://flaskuser:flaskpassword@localhost/indian_tourism_db
```

*   `SECRET_KEY`: A strong, random string for Flask session management.
*   `DATABASE_URL`: Connection string for your MySQL database. If you used `root` for the database, it would be `mysql+pymysql://root:your_mysql_password@localhost/indian_tourism_db`.

### Initialize Database with Data
The `dataset_loader.py` script generates a sample `indian_tourism.csv` and the `app.py` script will load this data into the `destinations` table if it's empty when the app starts.

## 4. Running the Application
Make sure your virtual environment is activated and your MySQL server is running.

```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)
python app.py
```

The application will typically run on `http://127.0.0.1:5000/`.

## 5. Accessing the Admin Panel
To access the admin panel, you first need to register a user and then manually promote that user to an admin role in the database (for a simple setup).

1.  **Register a new user** through the application's `/register` page.
2.  **Open your MySQL client** and update the `users` table to mark your registered user as an admin (this project does not have a specific `is_admin` column, but you can add one or just assume the first registered user is admin for testing).
    *   *Self-correction*: The current `models.py` and `app.py` do not have an `is_admin` field. For simplicity in this project, we will assume the admin panel is accessible to any logged-in user. In a production environment, proper role-based access control would be implemented.

## 6. Troubleshooting
*   **`ModuleNotFoundError`**: Ensure all dependencies are installed (`pip install -r requirements.txt`) and your virtual environment is activated.
*   **Database Connection Errors**: Double-check your `DATABASE_URL` in the `.env` file, MySQL server status, and user credentials.
*   **Empty Recommendations**: Ensure `indian_tourism.csv` is in the `dataset/` directory and the database initialization ran correctly.

If you encounter any issues, please refer to the `requirements.txt` for exact package versions and ensure your environment matches. If the problem persists, feel free to reach out for support. assistance.
