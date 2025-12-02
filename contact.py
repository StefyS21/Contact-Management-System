import sqlite3
import os

# --- 1. CONFIGURATION ---
DB_NAME = "contact_management_single_script.db"

def initialize_db():
    """Connects to the DB and creates the Contacts table if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Contacts (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Phone_no TEXT NOT NULL UNIQUE,
            Age INTEGER
        )
    ''')
    conn.commit()
    conn.close()
    print(f"Database setup complete: '{DB_NAME}' is ready.")

# --- 2. CORE TASK FUNCTIONS ---

def create_contact():
    """Task 1: Inserts a new contact."""
    print("\n--- NEW CONTACT ---")
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    age = input("Enter Age: ")
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO Contacts (Name, Phone_no, Age) VALUES (?, ?, ?)",
            (name, phone, age)
        )
        conn.commit()
        print(f"✅ Contact '{name}' created successfully!")
    except sqlite3.IntegrityError:
        print(f"❌ Error: Phone number {phone} already exists.")
    finally:
        conn.close()

def view_contacts(search_term=None):
    """Task 2 & 3: Fetches and displays contacts, optionally filtered by name."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    if search_term:
        # Task 3: Search contact by name (partial match)
        sql = "SELECT ID, Name, Phone_no, Age FROM Contacts WHERE Name LIKE ?"
        cursor.execute(sql, ('%' + search_term + '%',))
        print(f"\n--- Search Results for '{search_term}' ---")
    else:
        # Task 2: Viewing contact (all)
        sql = "SELECT ID, Name, Phone_no, Age FROM Contacts"
        cursor.execute(sql)
        print("\n--- All Contacts ---")

    rows = cursor.fetchall()

    if not rows:
        print("No contacts found.")
    else:
        # Print results in a neat table format
        print("{:<5} {:<20} {:<15} {:<5}".format("ID", "Name", "Phone No", "Age"))
        print("-" * 45)
        for row in rows:
            print("{:<5} {:<20} {:<15} {:<5}".format(*row))

    conn.close()

def update_phone():
    """Task 4: Updates the phone number for an existing contact by ID."""
    view_contacts() # Show current contacts to help user pick an ID
    print("\n--- UPDATE PHONE NUMBER ---")
    contact_id = input("Enter ID of contact to update: ")
    new_phone = input("Enter NEW Phone Number: ")
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        # Update Phone no
        cursor.execute(
            "UPDATE Contacts SET Phone_no = ? WHERE ID = ?",
            (new_phone, contact_id)
        )
        if cursor.rowcount == 0:
            print(f"⚠️ Warning: No contact found with ID {contact_id}.")
        else:
            conn.commit()
            print(f"📞 Contact ID {contact_id} updated successfully.")
    except sqlite3.IntegrityError:
        print(f"❌ Error: The new phone number {new_phone} is already in use.")
    finally:
        conn.close()

def delete_contact():
    """Task 5: Deletes a contact record by ID."""
    view_contacts() # Show current contacts to help user pick an ID
    print("\n--- DELETE CONTACT ---")
    contact_id = input("Enter ID of contact to delete: ")
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Deleting contact
    cursor.execute("DELETE FROM Contacts WHERE ID = ?", (contact_id,))
    
    if cursor.rowcount == 0:
        print(f"⚠️ Warning: No contact found with ID {contact_id}. Deletion failed.")
    else:
        conn.commit()
        print(f"🗑️ Contact ID {contact_id} deleted successfully.")
        
    conn.close()

# --- 3. MAIN MENU LOOP ---

def main_menu():
    """Presents the menu and handles user choice."""
    # Ensure the database file and table are ready
    initialize_db() 
    
    while True:
        print("\n==============================")
        print(" CONTACT MANAGEMENT SYSTEM")
        print("==============================")
        print("1. New Contact Creation")       # Task 1
        print("2. View All Contacts")          # Task 2
        print("3. Search Contact by Name")     # Task 3
        print("4. Update Phone Number")        # Task 4
        print("5. Deleting Contact")           # Task 5
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            create_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_name = input("Enter name or part of name to search: ")
            view_contacts(search_name)
        elif choice == '4':
            update_phone()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Exiting Contact Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

# --- Run the application ---
if __name__ == "__main__":
    main_menu()