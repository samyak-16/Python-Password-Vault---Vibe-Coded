# Simple Password Vault

A beginner-friendly password manager built with Python 3 and MySQL. This command-line application allows you to securely store, view, search, update, and delete website login credentials.

## 📋 Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [How to Run](#how-to-run)
- [Usage Guide](#usage-guide)
- [Code Summary](#code-summary)
- [Project Structure](#project-structure)

## ✨ Features

1. **Add Credential** - Store new website credentials (website, username, password)
2. **View All Credentials** - Display all stored credentials in a formatted table
3. **Search Credential** - Find credentials by website name
4. **Update Credential** - Modify username or password for existing websites
5. **Delete Credential** - Remove credentials with confirmation prompt
6. **Auto-Setup** - Automatically creates database and table on first run

## 🔧 Prerequisites

Before running this program, make sure you have:

1. **Python 3.x** installed on your system
   - Check by running: `python --version` or `python3 --version`

2. **MySQL Server** installed and running locally
   - MySQL should be running on your machine
   - You should know your MySQL username and password

3. **pip** (Python package installer)
   - Usually comes with Python installation

## 📦 Installation

### Step 1: Clone or Download the Project

Navigate to the project directory:
```bash
cd "Password Manager - Prabesh"
```

### Step 2: Install Required Dependencies

Install the MySQL connector library using pip:

```bash
pip install -r requirements.txt
```

Or install directly:
```bash
pip install mysql-connector-python
```

### Step 3: Verify MySQL is Running

Make sure your MySQL server is running. You can check this by:
- Opening MySQL Workbench
- Or running: `mysql -u root -p` in terminal/command prompt

## ⚙️ Configuration

### Step 1: Edit Database Credentials

Open `password_vault.py` in any text editor or IDE.

### Step 2: Update Database Configuration

Locate the database configuration section (around lines 10-14):

```python
# Database configuration
DB_HOST = "localhost"
DB_USER = "root"  # Change this to your MySQL username
DB_PASSWORD = "asdfghjkl"  # Change this to your MySQL password
DB_NAME = "password_manager"
```

**Edit the following values:**

1. **DB_USER**: Change `"root"` to your MySQL username (if different)
   ```python
   DB_USER = "your_mysql_username"
   ```

2. **DB_PASSWORD**: Change `"asdfghjkl"` to your actual MySQL password
   ```python
   DB_PASSWORD = "your_mysql_password"
   ```

3. **DB_HOST**: Usually `"localhost"` (only change if MySQL is on a different host)

4. **DB_NAME**: The database name (default is `"password_manager"` - you can change this if needed)

**Example:**
```python
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "MySecurePassword123"
DB_NAME = "password_manager"
```

### Step 3: Save the File

Save `password_vault.py` after making the changes.

## 🚀 How to Run

### Step 1: Open Terminal/Command Prompt

- **Windows**: Press `Win + R`, type `cmd`, and press Enter
- **Mac/Linux**: Open Terminal

### Step 2: Navigate to Project Directory

```bash
cd "C:\Users\Acer\OneDrive\Desktop\Programming Learnings\Web Development\Backend Projects\Password Manager - Prabesh"
```

### Step 3: Run the Program

```bash
python password_vault.py
```

Or if you have Python 3 specifically:
```bash
python3 password_vault.py
```

### Step 4: First Run Setup

On the first run, the program will:
- Connect to MySQL server
- Create the `password_manager` database (if it doesn't exist)
- Create the `vault` table with the required structure

You should see messages like:
```
✓ Successfully connected to MySQL server
✓ Database 'password_manager' is ready
✓ Table 'vault' is ready
```

### Step 5: Use the Menu

The program will display a menu with 6 options. Enter the number (1-6) to select an option.

## 📖 Usage Guide

### Menu Options

```
==================================================
     SIMPLE PASSWORD VAULT
==================================================
1. Add Credential
2. View All Credentials
3. Search Credential
4. Update Credential
5. Delete Credential
6. Exit
==================================================
```

### Adding a Credential

1. Select option `1` from the menu
2. Enter website name (e.g., "gmail.com")
3. Enter username
4. Enter password
5. The credential will be saved automatically

### Viewing All Credentials

1. Select option `2` from the menu
2. All stored credentials will be displayed in a table format

### Searching a Credential

1. Select option `3` from the menu
2. Enter the website name you want to search
3. The username and password will be displayed if found

### Updating a Credential

1. Select option `4` from the menu
2. Enter the website name
3. Choose what to update:
   - `1` for Username only
   - `2` for Password only
   - `3` for Both
4. Enter the new values

### Deleting a Credential

1. Select option `5` from the menu
2. Enter the website name
3. Type `yes` to confirm deletion

### Exiting the Program

1. Select option `6` from the menu
2. The program will exit gracefully

## 📝 Code Summary

### Overview

The program is structured as a single Python file (`password_vault.py`) with modular functions for each operation. It uses MySQL connector for database operations and implements prepared statements for security.

### Key Functions

#### 1. **Database Connection Functions**

- `create_connection()`: Establishes connection to MySQL server (without database)
- `get_db_connection()`: Connects to the specific `password_manager` database
- `create_database_and_table()`: Auto-creates database and table structure on first run

#### 2. **CRUD Operations**

- `add_credential()`: Inserts new website credentials into the vault table
- `view_credentials()`: Retrieves and displays all stored credentials
- `search_credential()`: Finds and displays credentials by website name
- `update_credential()`: Modifies existing username/password for a website
- `delete_credential()`: Removes a credential from the vault

#### 3. **UI Functions**

- `display_menu()`: Shows the main menu to the user
- `main()`: Main program loop that handles user input and calls appropriate functions

### Database Schema

**Database:** `password_manager`

**Table:** `vault`

| Column    | Type          | Constraints                |
|-----------|---------------|----------------------------|
| id        | INT           | PRIMARY KEY, AUTO_INCREMENT|
| website   | VARCHAR(255)  | NOT NULL, UNIQUE          |
| username  | VARCHAR(255)  | NOT NULL                  |
| password  | VARCHAR(255)  | NOT NULL                  |

### Security Features

1. **Prepared Statements**: All SQL queries use parameterized statements (`%s` placeholders) to prevent SQL injection attacks
2. **Input Validation**: Checks for empty fields before database operations
3. **Error Handling**: Comprehensive try-except blocks for graceful error handling
4. **Connection Management**: Properly closes database connections and cursors

### Code Flow

```
Program Start
    ↓
Connect to MySQL Server
    ↓
Create Database & Table (if not exists)
    ↓
Display Menu Loop
    ↓
User Selects Option (1-6)
    ↓
Execute Corresponding Function
    ↓
Return to Menu (or Exit)
```

### Important Code Patterns

1. **Prepared Statements Example:**
   ```python
   insert_query = "INSERT INTO vault (website, username, password) VALUES (%s, %s, %s)"
   cursor.execute(insert_query, (website, username, password))
   ```

2. **Connection Management:**
   ```python
   connection = get_db_connection()
   cursor = connection.cursor()
   try:
       # Database operations
   finally:
       cursor.close()
       connection.close()
   ```

3. **Error Handling:**
   ```python
   try:
       # Operation
   except Error as e:
       print(f"✗ Error: {e}")
   ```

## 📁 Project Structure

```
Password Manager - Prabesh/
│
├── password_vault.py      # Main application file
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🔍 Troubleshooting

### Common Issues

1. **"Error connecting to MySQL"**
   - Check if MySQL server is running
   - Verify username and password in `password_vault.py`
   - Ensure MySQL is installed correctly

2. **"ModuleNotFoundError: No module named 'mysql.connector'"**
   - Run: `pip install mysql-connector-python`
   - Or: `pip install -r requirements.txt`

3. **"Access denied for user"**
   - Double-check your MySQL username and password
   - Make sure the user has permission to create databases

4. **"Duplicate entry" error when adding**
   - The website already exists in the vault
   - Use the Update option (menu option 4) to modify it

## 📚 Learning Points

This project demonstrates:
- MySQL database operations (CRUD)
- Python database connectivity
- Command-line interface design
- Error handling in Python
- SQL prepared statements
- Database schema design
- Modular programming with functions

## 🎯 Future Enhancements (Optional)

- Password encryption/decryption
- Export credentials to CSV/JSON
- Password strength checker
- Search by username
- Backup and restore functionality
- GUI version using Tkinter

## 📄 License

This is a beginner-level educational project. Feel free to modify and learn from it!

---

**Happy Coding! 🚀**

#   P y t h o n - P a s s w o r d - V a u l t - - - V i b e - C o d e d  
 