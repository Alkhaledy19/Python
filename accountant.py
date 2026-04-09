"""
Accountant module for rental payment management and financial reporting.
Functions include recording payments, updating payments, generating reports.
"""

from datetime import datetime
import helpers
import constants



def record_payment():
    """
    Record a new rental payment.
    Prompts user for payment details and saves to payments file.
    """
    print("\n" + "="*60)
    print("RECORD RENTAL PAYMENT")
    print("="*60)
    
    # Get property ID
    property_id = input("Enter Property ID: ").strip().upper()
    if not helpers.validate_id(property_id, "Property ID"):
        print("Error: Invalid Property ID. Please enter a valid ID.")
        return
    
    # Verify property exists
    properties = helpers.read_file_data(constants.PROPERTIES_FILE)
    property_exists = False
    for prop in properties:
        parts = prop.split(constants.FIELD_SEPARATOR)
        if parts and parts[0].strip().upper() == property_id:
            property_exists = True
            break
    
    if not property_exists:
        print(f"Error: Property ID {property_id} not found.")
        return
    
    # Get tenant ID
    tenant_id = input("Enter Tenant ID: ").strip().upper()
    if not helpers.validate_id(tenant_id, "Tenant ID"):
        print("Error: Invalid Tenant ID. Please enter a valid ID.")
        return
    
    # Get payment amount
    amount_str = input("Enter Payment Amount (RM): ").strip()
    amount = helpers.validate_amount(amount_str)
    if amount < 0:
        print("Error: Invalid payment amount. Please enter a positive number.")
        return
    
    # Get payment date
    payment_date = input(f"Enter Payment Date (YYYY-MM-DD) [Press Enter for today: {helpers.get_current_date()}]: ").strip()
    if not payment_date:
        payment_date = helpers.get_current_date()
    
    if not helpers.validate_date(payment_date):
        print("Error: Invalid date format. Please use YYYY-MM-DD format.")
        return
    
    # Get due date
    due_date = input("Enter Due Date (YYYY-MM-DD): ").strip()
    if not helpers.validate_date(due_date):
        print("Error: Invalid due date format. Please use YYYY-MM-DD format.")
        return
    
    # Determine payment status
    if helpers.compare_dates(payment_date, due_date) > 0:
        status = constants.OVERDUE
        print(f"Warning: Payment date is after due date. Status set to {constants.OVERDUE}.")
    else:
        status = constants.PAID
    
    # Generate payment ID
    payment_id = helpers.get_next_id(constants.PAYMENTS_FILE, "PAY")
    
    # Create payment record
    payment_record = {
        'payment_id': payment_id,
        'property_id': property_id,
        'tenant_id': tenant_id,
        'amount': str(amount),
        'payment_date': payment_date,
        'status': status,
        'due_date': due_date
    }
    
    # Save payment record
    record_string = helpers.format_payment_record(payment_record)
    if helpers.append_to_file(constants.PAYMENTS_FILE, record_string):
        print(f"\nSuccess: Payment recorded successfully!")
        print(f"Payment ID: {payment_id}")
        print(f"Amount: {helpers.format_currency(amount)}")
        print(f"Status: {status}")
    else:
        print("Error: Failed to save payment record.")


def update_payment():
    """
    Update an existing rental payment.
    Allows updating payment amount, date, status, or due date.
    """
    print("\n" + "="*60)
    print("UPDATE RENTAL PAYMENT")
    print("="*60)
    
    # Get payment ID
    payment_id = input("Enter Payment ID to update: ").strip().upper()
    if not helpers.validate_id(payment_id, "Payment ID"):
        print("Error: Invalid Payment ID.")
        return
    
    # Read all payments
    payments = helpers.read_file_data(constants.PAYMENTS_FILE)
    payment_found = False
    updated_payments = []
    payment_to_update = None
    
    for payment in payments:
        payment_dict = helpers.parse_payment_record(payment)
        if payment_dict and payment_dict['payment_id'].upper() == payment_id:
            payment_found = True
            payment_to_update = payment_dict.copy()
            print("\nCurrent Payment Details:")
            print(f"Payment ID: {payment_to_update['payment_id']}")
            print(f"Property ID: {payment_to_update['property_id']}")
            print(f"Tenant ID: {payment_to_update['tenant_id']}")
            print(f"Amount: {helpers.format_currency(float(payment_to_update['amount']))}")
            print(f"Payment Date: {payment_to_update['payment_date']}")
            print(f"Due Date: {payment_to_update['due_date']}")
            print(f"Status: {payment_to_update['status']}")
            print("\nWhat would you like to update?")
            print("1. Amount")
            print("2. Payment Date")
            print("3. Due Date")
            print("4. Status")
            print("5. Cancel")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                new_amount_str = input("Enter new amount (RM): ").strip()
                new_amount = helpers.validate_amount(new_amount_str)
                if new_amount > 0:
                    payment_to_update['amount'] = str(new_amount)
                    print("Amount updated successfully.")
                else:
                    print("Error: Invalid amount. Update cancelled.")
                    payment_to_update = None
            
            elif choice == "2":
                new_date = input("Enter new payment date (YYYY-MM-DD): ").strip()
                if helpers.validate_date(new_date):
                    payment_to_update['payment_date'] = new_date
                    # Recalculate status based on new payment date
                    if helpers.compare_dates(new_date, payment_to_update['due_date']) > 0:
                        payment_to_update['status'] = constants.OVERDUE
                    elif payment_to_update['status'] == constants.OVERDUE:
                        payment_to_update['status'] = constants.PAID
                    print("Payment date updated successfully.")
                else:
                    print("Error: Invalid date format. Update cancelled.")
                    payment_to_update = None
            
            elif choice == "3":
                new_due_date = input("Enter new due date (YYYY-MM-DD): ").strip()
                if helpers.validate_date(new_due_date):
                    payment_to_update['due_date'] = new_due_date
                    # Recalculate status based on new due date
                    if helpers.compare_dates(payment_to_update['payment_date'], new_due_date) > 0:
                        payment_to_update['status'] = constants.OVERDUE
                    else:
                        payment_to_update['status'] = constants.PAID
                    print("Due date updated successfully.")
                else:
                    print("Error: Invalid date format. Update cancelled.")
                    payment_to_update = None
            
            elif choice == "4":
                print(f"\nCurrent Status: {payment_to_update['status']}")
                print("1. PAID")
                print("2. OUTSTANDING")
                print("3. OVERDUE")
                status_choice = input("Enter new status (1-3): ").strip()
                if status_choice == "1":
                    payment_to_update['status'] = constants.PAID
                    print("Status updated to PAID.")
                elif status_choice == "2":
                    payment_to_update['status'] = constants.OUTSTANDING
                    print("Status updated to OUTSTANDING.")
                elif status_choice == "3":
                    payment_to_update['status'] = constants.OVERDUE
                    print("Status updated to OVERDUE.")
                else:
                    print("Error: Invalid choice. Update cancelled.")
                    payment_to_update = None
            
            elif choice == "5":
                print("Update cancelled.")
                payment_to_update = None
            else:
                print("Error: Invalid choice. Update cancelled.")
                payment_to_update = None
            
            if payment_to_update:
                updated_record = helpers.format_payment_record(payment_to_update)
                updated_payments.append(updated_record)
            else:
                updated_payments.append(payment)
        else:
            updated_payments.append(payment)
    
    if not payment_found:
        print(f"Error: Payment ID {payment_id} not found.")
        return
    
    if payment_to_update:
        # Write updated payments back to file
        if helpers.write_file_data(constants.PAYMENTS_FILE, updated_payments):
            print("\nSuccess: Payment updated successfully!")
        else:
            print("Error: Failed to update payment record.")


def delete_payment():
    """
    Delete an existing rental payment.
    Prompts user for payment ID, displays details, and confirms deletion.
    """
    print("\n" + "="*60)
    print("DELETE RENTAL PAYMENT")
    print("="*60)
    
    # Get payment ID
    payment_id = input("Enter Payment ID to delete: ").strip().upper()
    if not helpers.validate_id(payment_id, "Payment ID"):
        print("Error: Invalid Payment ID.")
        return
    
    # Read all payments
    payments = helpers.read_file_data(constants.PAYMENTS_FILE)
    payment_found = False
    payment_to_delete = None
    
    # Search for payment
    for payment in payments:
        payment_dict = helpers.parse_payment_record(payment)
        if payment_dict and payment_dict['payment_id'].upper() == payment_id:
            payment_found = True
            payment_to_delete = payment_dict
            break
    
    if not payment_found:
        print(f"Error: Payment ID {payment_id} not found.")
        return
    
    # Display payment details
    print("\nPayment Details to Delete:")
    print("-" * 60)
    print(f"Payment ID: {payment_to_delete['payment_id']}")
    print(f"Property ID: {payment_to_delete['property_id']}")
    print(f"Tenant ID: {payment_to_delete['tenant_id']}")
    print(f"Amount: {helpers.format_currency(float(payment_to_delete['amount']))}")
    print(f"Payment Date: {payment_to_delete['payment_date']}")
    print(f"Due Date: {payment_to_delete['due_date']}")
    print(f"Status: {payment_to_delete['status']}")
    print("-" * 60)
    
    # Confirm deletion
    confirm = input("\nAre you sure you want to delete this payment? (yes/no): ").strip().lower()
    
    if confirm != 'yes':
        print("Deletion cancelled.")
        return
    
    # Remove payment from list
    updated_payments = []
    for payment in payments:
        payment_dict = helpers.parse_payment_record(payment)
        if payment_dict and payment_dict['payment_id'].upper() != payment_id:
            updated_payments.append(payment)
    
    # Write updated payments back to file
    if helpers.write_file_data(constants.PAYMENTS_FILE, updated_payments):
        print(f"\nSuccess: Payment {payment_id} deleted successfully!")
    else:
        print("Error: Failed to delete payment record.")


def generate_income_summary():
    """
    Generate income summary showing total income from all paid payments.
    """
    print("\n" + "="*60)
    print("INCOME SUMMARY")
    print("="*60)
    
    payments = helpers.read_file_data(constants.PAYMENTS_FILE)
    
    total_income = 0.0
    paid_count = 0
    payment_details = []
    
    for payment in payments:
        payment_dict = helpers.parse_payment_record(payment)
        if payment_dict:
            if payment_dict['status'] == constants.PAID or payment_dict['status'] == constants.OVERDUE:
                amount = float(payment_dict['amount'])
                total_income += amount
                paid_count += 1
                payment_details.append({
                    'payment_id': payment_dict['payment_id'],
                    'property_id': payment_dict['property_id'],
                    'tenant_id': payment_dict['tenant_id'],
                    'amount': amount,
                    'payment_date': payment_dict['payment_date']
                })
    
    print(f"\nTotal Number of Paid Payments: {paid_count}")
    print(f"Total Income: {helpers.format_currency(total_income)}")
    print(f"\nDetailed List of Paid Payments:")
    print("-" * 60)
    print("Payment ID | Property ID | Tenant ID | Amount | Payment Date | Status")
    print("-" * 60)
    
    for detail in payment_details:
        print(f"{detail['payment_id']} | {detail['property_id']} | {detail['tenant_id']} | "
              f"{helpers.format_currency(detail['amount'])} | {detail['payment_date']} | PAID")
    
    print("-" * 60)
    print(f"Total: {helpers.format_currency(total_income)}")
    print("="*60)
    
    # Ask if user wants to save summary to file
    save_choice = input("\nSave this summary to file? (y/n): ").strip().lower()
    if save_choice == 'y':
        summary_filename = f"income_summary_{helpers.get_current_date()}.txt"
        summary_lines = [
            "INCOME SUMMARY",
            "="*60,
            f"Generated Date: {helpers.get_current_date()}",
            f"Total Number of Paid Payments: {paid_count}",
            f"Total Income: {helpers.format_currency(total_income)}",
            "",
            "Detailed List of Paid Payments:",
            "-" * 60,
            "Payment ID | Property ID | Tenant ID | Amount | Payment Date | Status"
        ]
        
        for detail in payment_details:
            summary_lines.append(
                f"{detail['payment_id']} | {detail['property_id']} | {detail['tenant_id']} | "
                f"{helpers.format_currency(detail['amount'])} | {detail['payment_date']} | PAID"
            )
        
        summary_lines.extend([
            "-" * 60,
            f"Total: {helpers.format_currency(total_income)}",
            "="*60
        ])
        
        if helpers.write_file_data(summary_filename, summary_lines):
            print(f"Summary saved to {summary_filename}")
        else:
            print("Error: Failed to save summary file.")


def generate_outstanding_payments():
    """
    Generate list of outstanding (unpaid) payments.
    """
    print("\n" + "="*60)
    print("OUTSTANDING PAYMENTS LIST")
    print("="*60)
    
    payments = helpers.read_file_data(constants.PAYMENTS_FILE)
    current_date = helpers.get_current_date()
    
    outstanding_payments = []
    total_outstanding = 0.0
    
    for payment in payments:
        payment_dict = helpers.parse_payment_record(payment)
        if payment_dict:
            if payment_dict['status'] == constants.OUTSTANDING or payment_dict['status'] == constants.OVERDUE:
                amount = float(payment_dict['amount'])
                total_outstanding += amount
                days_overdue = 0
                
                # Calculate days overdue if payment is overdue
                if helpers.compare_dates(current_date, payment_dict['due_date']) > 0:
                    try:
                        due = datetime.strptime(payment_dict['due_date'], constants.DATE_FORMAT)
                        current = datetime.strptime(current_date, constants.DATE_FORMAT)
                        days_overdue = (current - due).days
                    except ValueError:
                        days_overdue = 0
                
                outstanding_payments.append({
                    'payment_id': payment_dict['payment_id'],
                    'property_id': payment_dict['property_id'],
                    'tenant_id': payment_dict['tenant_id'],
                    'amount': amount,
                    'due_date': payment_dict['due_date'],
                    'status': payment_dict['status'],
                    'days_overdue': days_overdue
                })
    
    if not outstanding_payments:
        print("\nNo outstanding payments found.")
        print("All payments are up to date!")
        return
    
    print(f"\nTotal Number of Outstanding Payments: {len(outstanding_payments)}")
    print(f"Total Outstanding Amount: {helpers.format_currency(total_outstanding)}")
    print("\nDetailed List of Outstanding Payments:")
    print("-" * 70)
    print(f"{'Payment ID':<12} | {'Property ID':<12} | {'Tenant ID':<10} | {'Amount':<15} | {'Due Date':<12} | {'Days Overdue':<12}")
    print("-" * 70)
    
    for payment in outstanding_payments:
        print(f"{payment['payment_id']:<12} | {payment['property_id']:<12} | {payment['tenant_id']:<10} | "
              f"{helpers.format_currency(payment['amount']):<15} | {payment['due_date']:<12} | {payment['days_overdue']:<12}")
    
    print("-" * 70)
    print(f"Total Outstanding: {helpers.format_currency(total_outstanding)}")
    print("="*60)
    
    # Ask if user wants to save list to file
    save_choice = input("\nSave this list to file? (y/n): ").strip().lower()
    if save_choice == 'y':
        list_filename = f"outstanding_payments_{helpers.get_current_date()}.txt"
        list_lines = [
            "OUTSTANDING PAYMENTS LIST",
            "="*60,
            f"Generated Date: {helpers.get_current_date()}",
            f"Total Number of Outstanding Payments: {len(outstanding_payments)}",
            f"Total Outstanding Amount: {helpers.format_currency(total_outstanding)}",
            "",
            "Detailed List of Outstanding Payments:",
            "-" * 70
        ]
        
        list_lines.append(f"{'Payment ID':<12} | {'Property ID':<12} | {'Tenant ID':<10} | {'Amount':<15} | {'Due Date':<12} | {'Days Overdue':<12}")
        list_lines.append("-" * 70)
        
        for payment in outstanding_payments:
            list_lines.append(
                f"{payment['payment_id']:<12} | {payment['property_id']:<12} | {payment['tenant_id']:<10} | "
                f"{helpers.format_currency(payment['amount']):<15} | {payment['due_date']:<12} | {payment['days_overdue']:<12}"
            )
        
        list_lines.extend([
            "-" * 70,
            f"Total Outstanding: {helpers.format_currency(total_outstanding)}",
            "="*60
        ])
        
        if helpers.write_file_data(list_filename, list_lines):
            print(f"List saved to {list_filename}")
        else:
            print("Error: Failed to save list file.")


def generate_monthly_financial_summary():
    """
    Generate monthly financial summary for a specific month and year.
    Shows income, outstanding payments, and net balance.
    """
    print("\n" + "="*60)
    print("MONTHLY FINANCIAL SUMMARY")
    print("="*60)
    
    # Get month and year from user
    year = input("Enter Year (YYYY): ").strip()
    month = input("Enter Month (MM): ").strip()
    
    # Validate year and month
    try:
        year_int = int(year)
        month_int = int(month)
        if month_int < 1 or month_int > 12:
            print("Error: Invalid month. Must be between 01 and 12.")
            return
        if year_int < 2000 or year_int > 2100:
            print("Error: Invalid year.")
            return
    except ValueError:
        print("Error: Year and month must be numeric.")
        return
    
    month_str = f"{year}-{month:0>2}"
    
    payments = helpers.read_file_data(constants.PAYMENTS_FILE)
    
    monthly_income = 0.0
    monthly_outstanding = 0.0
    income_count = 0
    outstanding_count = 0
    income_details = []
    outstanding_details = []
    
    for payment in payments:
        payment_dict = helpers.parse_payment_record(payment)
        if payment_dict:
            # Check if payment date or due date falls in the specified month
            payment_date = payment_dict['payment_date']
            due_date = payment_dict['due_date']
            
            is_in_month = False
            if payment_date.startswith(month_str):
                is_in_month = True
            elif due_date.startswith(month_str) and payment_dict['status'] == constants.OUTSTANDING:
                is_in_month = True
            
            if is_in_month:
                amount = float(payment_dict['amount'])
                if payment_dict['status'] == constants.PAID or payment_dict['status'] == constants.OVERDUE:
                    monthly_income += amount
                    income_count += 1
                    income_details.append(payment_dict)
                elif payment_dict['status'] == constants.OUTSTANDING:
                    monthly_outstanding += amount
                    outstanding_count += 1
                    outstanding_details.append(payment_dict)
    
    net_balance = monthly_income - monthly_outstanding
    
    # Display summary
    print(f"\nFinancial Summary for {month_str}")
    print("="*60)
    print("\nINCOME:")
    print(f"  Number of Payments Received: {income_count}")
    print(f"  Total Income: {helpers.format_currency(monthly_income)}")
    
    print("\nOUTSTANDING PAYMENTS:")
    print(f"  Number of Outstanding Payments: {outstanding_count}")
    print(f"  Total Outstanding Amount: {helpers.format_currency(monthly_outstanding)}")
    
    print("\nFINANCIAL SUMMARY:")
    print(f"  Total Income: {helpers.format_currency(monthly_income)}")
    print(f"  Total Outstanding: {helpers.format_currency(monthly_outstanding)}")
    print(f"  Net Balance: {helpers.format_currency(net_balance)}")
    
    if income_details:
        print("\n  Income Details:")
        print("  " + "-" * 58)
        for detail in income_details:
            print(f"  {detail['payment_id']} | {detail['property_id']} | "
                  f"{helpers.format_currency(float(detail['amount']))} | {detail['payment_date']}")
    
    if outstanding_details:
        print("\n  Outstanding Details:")
        print("  " + "-" * 58)
        for detail in outstanding_details:
            print(f"  {detail['payment_id']} | {detail['property_id']} | "
                  f"{helpers.format_currency(float(detail['amount']))} | Due: {detail['due_date']}")
    
    print("="*60)
    
    # Save to financial summary file
    summary_lines = [
        f"MONTHLY FINANCIAL SUMMARY - {month_str}",
        "="*60,
        f"Generated Date: {helpers.get_current_date()}",
        "",
        "INCOME:",
        f"  Number of Payments Received: {income_count}",
        f"  Total Income: {helpers.format_currency(monthly_income)}",
        "",
        "OUTSTANDING PAYMENTS:",
        f"  Number of Outstanding Payments: {outstanding_count}",
        f"  Total Outstanding Amount: {helpers.format_currency(monthly_outstanding)}",
        "",
        "FINANCIAL SUMMARY:",
        f"  Total Income: {helpers.format_currency(monthly_income)}",
        f"  Total Outstanding: {helpers.format_currency(monthly_outstanding)}",
        f"  Net Balance: {helpers.format_currency(net_balance)}"
    ]
    
    if income_details:
        summary_lines.extend([
            "",
            "Income Details:",
            "-" * 58
        ])
        for detail in income_details:
            summary_lines.append(
                f"{detail['payment_id']} | {detail['property_id']} | "
                f"{helpers.format_currency(float(detail['amount']))} | {detail['payment_date']}"
            )
    
    if outstanding_details:
        summary_lines.extend([
            "",
            "Outstanding Details:",
            "-" * 58
        ])
        for detail in outstanding_details:
            summary_lines.append(
                f"{detail['payment_id']} | {detail['property_id']} | "
                f"{helpers.format_currency(float(detail['amount']))} | Due: {detail['due_date']}"
            )
    
    summary_lines.append("="*60)
    
    if helpers.append_to_file(constants.FINANCIAL_SUMMARY_FILE, "\n".join(summary_lines)):
        print(f"\nSummary saved to {constants.FINANCIAL_SUMMARY_FILE}")
    else:
        print("Error: Failed to save financial summary.")


def accountant_menu():
    """
    Display and handle accountant menu options.
    """
    menu_items = [
        ("1", "Record Rental Payment", record_payment),
        ("2", "Update Rental Payment", update_payment),
        ("3", "Delete Rental Payment", delete_payment),
        ("4", "Generate Income Summary", generate_income_summary),
        ("5", "Generate Outstanding Payments List", generate_outstanding_payments),
        ("6", "Generate Monthly Financial Summary", generate_monthly_financial_summary),
        ("7", "Return to Main Menu", None)
    ]
    
    while True:
        print("\n" + "="*60)
        print("ACCOUNTANT MENU")
        print("="*60)
        
        for item in menu_items:
            print(f"{item[0]}. {item[1]}")
        
        print("="*60)
        
        choice = input("Enter your choice (1-7): ").strip()
        
        menu_found = False
        for menu_option, menu_name, menu_function in menu_items:
            if choice == menu_option:
                menu_found = True
                if choice == "7":
                    print("Returning to main menu...")
                    break
                else:
                    menu_function()
                break
        
        if not menu_found:
            print("Error: Invalid choice. Please enter a number between 1 and 7.")
        
        if choice == "7":
            break
        
        input("\nPress Enter to continue...")
