"""
Main entry point for the Rental Property Management System.
Provides menu-driven interface for different user roles.
"""

import accountant
import helpers
import constants


def initialize_data_files():
    """
    Initialize data files if they don't exist.
    Creates empty files with proper structure.
    """
    files_to_create = [
        constants.PAYMENTS_FILE,
        constants.PROPERTIES_FILE,
        constants.TENANTS_FILE,
        constants.FINANCIAL_SUMMARY_FILE
    ]
    
    for filename in files_to_create:
        try:
            with open(filename, 'a', encoding='utf-8') as file:
                pass  # Create empty file if it doesn't exist
        except IOError:
            print(f"Warning: Could not create/access file {filename}")


def display_main_menu():
    """
    Display the main menu and handle user role selection.
    """
    print("\n" + "="*60)
    print("RENTAL PROPERTY MANAGEMENT SYSTEM")
    print("="*60)
    print("Select your role:")
    print("1. Accountant")
    print("2. Exit")
    print("="*60)


def main():
    """
    Main function to run the rental property management system.
    """
    print("Welcome to the Rental Property Management System!")
    
    # Initialize data files
    initialize_data_files()
    
    # Main program loop
    while True:
        display_main_menu()
        choice = input("Enter your choice (1-2): ").strip()
        
        if choice == "1":
            # Navigate to accountant menu
            accountant.accountant_menu()
        elif choice == "2":
            print("\nThank you for using the Rental Property Management System!")
            print("Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please enter 1 or 2.")
        
        if choice != "2":
            input("\nPress Enter to continue...")


# Run the main program
if __name__ == "__main__":
    main()
