"""
Simple Password Vault - A beginner-friendly password manager
Uses Python 3 and MySQL to store website credentials
"""

import mysql.connector
from mysql.connector import Error


# Database configuration
DB_HOST = "localhost"
DB_USER = "root"  # Change this to your MySQL username
DB_PASSWORD = "asdfghjkl"  # Change this to your MySQL password
DB_NAME = "password_manager"


def create_connection():
    """
    Creates a connection to MySQL server.
    Returns the connection object if successful, None otherwise.
    """
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        if connection.is_connected():
            print("✓ Successfully connected to MySQL server")
            return connection
    except Error as e:
        print(f"✗ Error connecting to MySQL: {e}")
        return None


def create_database_and_table(connection):
    """
    Creates the database and table if they don't exist.
    This function is called on first run to set up the database structure.
    """
    cursor = connection.cursor()
    
    try:
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        print(f"✓ Database '{DB_NAME}' is ready")
        
        # Use the database
        cursor.execute(f"USE {DB_NAME}")
        
        # Create table if it doesn't exist
        create_table_query = """
        CREATE TABLE IF NOT EXISTS vault (
            id INT PRIMARY KEY AUTO_INCREMENT,
            website VARCHAR(255) NOT NULL,
            username VARCHAR(255) NOT NULL,
            password VARCHAR(255) NOT NULL,
            UNIQUE KEY unique_website (website)
        )
        """
        cursor.execute(create_table_query)
        print(f"✓ Table 'vault' is ready")
        
        connection.commit()
        
    except Error as e:
        print(f"✗ Error creating database/table: {e}")
    finally:
        cursor.close()


def get_db_connection():
    """
    Gets a connection to the specific database.
    Returns the connection object if successful, None otherwise.
    """
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return connection
    except Error as e:
        print(f"✗ Error connecting to database: {e}")
        return None


def add_credential():
    """
    Adds a new credential to the vault.
    Prompts user for website, username, and password.
    """
    print("\n--- Add New Credential ---")
    website = input("Enter website name: ").strip()
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    
    if not website or not username or not password:
        print("✗ All fields are required!")
        return
    
    connection = get_db_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Using prepared statement to prevent SQL injection
        insert_query = "INSERT INTO vault (website, username, password) VALUES (%s, %s, %s)"
        cursor.execute(insert_query, (website, username, password))
        connection.commit()
        print(f"✓ Credential for '{website}' added successfully!")
        
    except Error as e:
        if "Duplicate entry" in str(e):
            print(f"✗ Website '{website}' already exists! Use Update option to modify it.")
        else:
            print(f"✗ Error adding credential: {e}")
    finally:
        cursor.close()
        connection.close()


def view_credentials():
    """
    Displays all credentials stored in the vault.
    Shows website, username, and password in a formatted table.
    """
    print("\n--- All Credentials ---")
    
    connection = get_db_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Fetch all records
        cursor.execute("SELECT id, website, username, password FROM vault ORDER BY website")
        records = cursor.fetchall()
        
        if not records:
            print("No credentials found. The vault is empty.")
        else:
            # Print header
            print(f"\n{'ID':<5} {'Website':<30} {'Username':<30} {'Password':<30}")
            print("-" * 95)
            
            # Print each record
            for record in records:
                print(f"{record[0]:<5} {record[1]:<30} {record[2]:<30} {record[3]:<30}")
            
            print(f"\nTotal: {len(records)} credential(s)")
        
    except Error as e:
        print(f"✗ Error viewing credentials: {e}")
    finally:
        cursor.close()
        connection.close()


def search_credential():
    """
    Searches for a credential by website name.
    Displays the username and password if found.
    """
    print("\n--- Search Credential ---")
    website = input("Enter website name to search: ").strip()
    
    if not website:
        print("✗ Website name cannot be empty!")
        return
    
    connection = get_db_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # Using prepared statement for safe search
        search_query = "SELECT website, username, password FROM vault WHERE website = %s"
        cursor.execute(search_query, (website,))
        record = cursor.fetchone()
        
        if record:
            print(f"\n✓ Credential found for '{website}':")
            print(f"  Website: {record[0]}")
            print(f"  Username: {record[1]}")
            print(f"  Password: {record[2]}")
        else:
            print(f"✗ No credential found for website '{website}'")
        
    except Error as e:
        print(f"✗ Error searching credential: {e}")
    finally:
        cursor.close()
        connection.close()


def update_credential():
    """
    Updates the username or password for a given website.
    Prompts user to choose what to update.
    """
    print("\n--- Update Credential ---")
    website = input("Enter website name to update: ").strip()
    
    if not website:
        print("✗ Website name cannot be empty!")
        return
    
    connection = get_db_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # First, check if the website exists
        check_query = "SELECT username, password FROM vault WHERE website = %s"
        cursor.execute(check_query, (website,))
        record = cursor.fetchone()
        
        if not record:
            print(f"✗ No credential found for website '{website}'")
            return
        
        print(f"\nCurrent credential for '{website}':")
        print(f"  Username: {record[0]}")
        print(f"  Password: {record[1]}")
        
        print("\nWhat would you like to update?")
        print("1. Username")
        print("2. Password")
        print("3. Both")
        
        choice = input("Enter your choice (1/2/3): ").strip()
        
        if choice == "1":
            new_username = input("Enter new username: ").strip()
            if new_username:
                update_query = "UPDATE vault SET username = %s WHERE website = %s"
                cursor.execute(update_query, (new_username, website))
                connection.commit()
                print(f"✓ Username updated successfully for '{website}'!")
            else:
                print("✗ Username cannot be empty!")
        
        elif choice == "2":
            new_password = input("Enter new password: ").strip()
            if new_password:
                update_query = "UPDATE vault SET password = %s WHERE website = %s"
                cursor.execute(update_query, (new_password, website))
                connection.commit()
                print(f"✓ Password updated successfully for '{website}'!")
            else:
                print("✗ Password cannot be empty!")
        
        elif choice == "3":
            new_username = input("Enter new username: ").strip()
            new_password = input("Enter new password: ").strip()
            if new_username and new_password:
                update_query = "UPDATE vault SET username = %s, password = %s WHERE website = %s"
                cursor.execute(update_query, (new_username, new_password, website))
                connection.commit()
                print(f"✓ Credential updated successfully for '{website}'!")
            else:
                print("✗ Both username and password are required!")
        
        else:
            print("✗ Invalid choice!")
        
    except Error as e:
        print(f"✗ Error updating credential: {e}")
    finally:
        cursor.close()
        connection.close()


def delete_credential():
    """
    Deletes a credential from the vault based on website name.
    Asks for confirmation before deleting.
    """
    print("\n--- Delete Credential ---")
    website = input("Enter website name to delete: ").strip()
    
    if not website:
        print("✗ Website name cannot be empty!")
        return
    
    connection = get_db_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    
    try:
        # First, check if the website exists
        check_query = "SELECT username FROM vault WHERE website = %s"
        cursor.execute(check_query, (website,))
        record = cursor.fetchone()
        
        if not record:
            print(f"✗ No credential found for website '{website}'")
            return
        
        # Ask for confirmation
        confirm = input(f"Are you sure you want to delete credential for '{website}'? (yes/no): ").strip().lower()
        
        if confirm == "yes":
            delete_query = "DELETE FROM vault WHERE website = %s"
            cursor.execute(delete_query, (website,))
            connection.commit()
            print(f"✓ Credential for '{website}' deleted successfully!")
        else:
            print("✗ Deletion cancelled.")
        
    except Error as e:
        print(f"✗ Error deleting credential: {e}")
    finally:
        cursor.close()
        connection.close()


def display_menu():
    """
    Displays the main menu options to the user.
    """
    print("\n" + "="*50)
    print("     SIMPLE PASSWORD VAULT")
    print("="*50)
    print("1. Add Credential")
    print("2. View All Credentials")
    print("3. Search Credential")
    print("4. Update Credential")
    print("5. Delete Credential")
    print("6. Exit")
    print("="*50)


def main():
    """
    Main function that runs the password vault program.
    Sets up the database and runs the menu loop.
    """
    print("Welcome to Simple Password Vault!")
    print("Setting up database...")
    
    # Create initial connection to set up database
    connection = create_connection()
    if connection is None:
        print("\n✗ Failed to connect to MySQL. Please check your MySQL configuration.")
        print("Make sure MySQL is running and update DB_USER and DB_PASSWORD in the code.")
        return
    
    # Create database and table
    create_database_and_table(connection)
    connection.close()
    
    # Main menu loop
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            add_credential()
        elif choice == "2":
            view_credentials()
        elif choice == "3":
            search_credential()
        elif choice == "4":
            update_credential()
        elif choice == "5":
            delete_credential()
        elif choice == "6":
            print("\n✓ Thank you for using Simple Password Vault!")
            print("Goodbye!")
            break
        else:
            print("\n✗ Invalid choice! Please enter a number between 1 and 6.")
        
        # Pause before showing menu again
        input("\nPress Enter to continue...")


# Run the program
if __name__ == "__main__":
    main()

