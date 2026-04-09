# 6. Additional Features

This document describes the extra functionalities implemented to enhance the Hotel Reservation Management System (HRMS) "StayEase" beyond the basic CRUD operations.

---

## 6.1 Automatic Payment ID Generation

**Description:** The system automatically generates unique payment IDs in sequential format (PAY0001, PAY0002, etc.) without requiring manual input. This ensures no duplicate IDs and maintains data integrity.

**Location:** `helpers.py`, Lines 125-154

**Source Code:**
```python
def get_next_id(filename, id_prefix):
    """
    Generate the next unique ID for a record type.
    
    Args:
        filename (str): File to search for existing IDs
        id_prefix (str): Prefix for the ID (e.g., "PAY", "TEN")
        
    Returns:
        str: Next available ID
    """
    existing_ids = []
    data = read_file_data(filename)
    
    for line in data:
        parts = line.split(constants.FIELD_SEPARATOR)
        if parts and parts[0].startswith(id_prefix):
            try:
                # Extract number from ID
                id_num = int(parts[0][len(id_prefix):])
                existing_ids.append(id_num)
            except ValueError:
                continue
    
    if existing_ids:
        next_num = max(existing_ids) + 1
    else:
        next_num = 1
    
    return f"{id_prefix}{next_num:04d}"
```

**Usage:** Called in `record_payment()` function at Line 75 of `accountant.py`:
```python
payment_id = helpers.get_next_id(constants.PAYMENTS_FILE, "PAY")
```

---

## 6.2 Automatic Payment Status Calculation

**Description:** The system automatically determines payment status (PAID, OUTSTANDING, OVERDUE) based on payment date and due date comparison, eliminating manual status entry errors.

**Location:** `accountant.py`, Lines 67-72

**Source Code:**
```python
# Determine payment status
if helpers.compare_dates(payment_date, due_date) > 0:
    status = constants.OVERDUE
    print(f"Warning: Payment date is after due date. Status set to {constants.OVERDUE}.")
else:
    status = constants.PAID
```

**Additional Feature:** Status is automatically recalculated when payment date or due date is updated in the `update_payment()` function (Lines 156-160, 171-174).

---

## 6.3 Comprehensive Input Validation System

**Description:** Multiple validation functions ensure data integrity by checking formats, ranges, and data types before processing.

**Location:** `helpers.py`, Lines 70-122

**Source Code Snippets:**

### Date Validation (Lines 70-84):
```python
def validate_date(date_string):
    """
    Validate if a string is a valid date in YYYY-MM-DD format.
    """
    try:
        datetime.strptime(date_string, constants.DATE_FORMAT)
        return True
    except ValueError:
        return False
```

### Amount Validation (Lines 87-104):
```python
def validate_amount(amount_string):
    """
    Validate if a string represents a valid positive number.
    """
    try:
        amount = float(amount_string)
        if amount > 0:
            return amount
        else:
            return -1.0
    except ValueError:
        return -1.0
```

### ID Validation (Lines 107-122):
```python
def validate_id(id_string, id_type="ID"):
    """
    Validate if a string represents a valid ID (non-empty alphanumeric).
    """
    if not id_string or not id_string.strip():
        return False
    if id_string.strip().replace('-', '').replace('_', '').isalnum():
        return True
    return False
```

---

## 6.4 Currency Formatting

**Description:** Automatic formatting of monetary values in Malaysian Ringgit (RM) format with thousand separators and two decimal places for better readability.

**Location:** `helpers.py`, Lines 237-247

**Source Code:**
```python
def format_currency(amount):
    """
    Format amount as currency string.
    
    Args:
        amount (float): Amount to format
        
    Returns:
        str: Formatted currency string
    """
    return f"RM {amount:,.2f}"
```

**Example Output:** `RM 1,500.00` instead of `1500.0`

---

## 6.5 Days Overdue Calculation

**Description:** Automatically calculates the number of days a payment is overdue by comparing current date with due date, providing valuable information for debt management.

**Location:** `accountant.py`, Lines 392-398

**Source Code:**
```python
# Calculate days overdue if payment is overdue
if helpers.compare_dates(current_date, payment_dict['due_date']) > 0:
    try:
        due = datetime.strptime(payment_dict['due_date'], constants.DATE_FORMAT)
        current = datetime.strptime(current_date, constants.DATE_FORMAT)
        days_overdue = (current - due).days
    except ValueError:
        days_overdue = 0
```

**Usage:** Displayed in the Outstanding Payments Report to show how long each payment has been overdue.

---

## 6.6 Automatic File Initialization

**Description:** The system automatically creates all necessary data files upon startup if they don't exist, ensuring smooth operation without manual file setup.

**Location:** `main.py`, Lines 11-28

**Source Code:**
```python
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
```

**Benefit:** Users don't need to manually create data files before running the system.

---

## 6.7 Date Comparison Utility

**Description:** A reusable function for comparing dates in YYYY-MM-DD format, used throughout the system for status calculations and date validations.

**Location:** `helpers.py`, Lines 203-224

**Source Code:**
```python
def compare_dates(date1, date2):
    """
    Compare two dates in YYYY-MM-DD format.
    
    Args:
        date1 (str): First date string
        date2 (str): Second date string
        
    Returns:
        int: -1 if date1 < date2, 0 if equal, 1 if date1 > date2
    """
    try:
        d1 = datetime.strptime(date1, constants.DATE_FORMAT)
        d2 = datetime.strptime(date2, constants.DATE_FORMAT)
        if d1 < d2:
            return -1
        elif d1 > d2:
            return 1
        else:
            return 0
    except ValueError:
        return 0
```

**Usage:** Used in payment status calculation, days overdue calculation, and date validation throughout the system.

---

## 6.8 Current Date Auto-Fill

**Description:** When recording payments, users can press Enter to automatically use today's date instead of manually entering it, improving user experience and reducing input errors.

**Location:** `accountant.py`, Lines 53-55

**Source Code:**
```python
# Get payment date
payment_date = input(f"Enter Payment Date (YYYY-MM-DD) [Press Enter for today: {helpers.get_current_date()}]: ").strip()
if not payment_date:
    payment_date = helpers.get_current_date()
```

**Helper Function:** `helpers.py`, Lines 227-234
```python
def get_current_date():
    """
    Get current date in YYYY-MM-DD format.
    """
    return datetime.now().strftime(constants.DATE_FORMAT)
```

---

## 6.9 Report Export to File

**Description:** Users can save generated reports to external text files with timestamps, allowing for record keeping and sharing.

**Location:** `accountant.py`

**Implementation Examples:**

### Income Summary Export (Lines 336-366):
```python
save_choice = input("\nSave this summary to file? (y/n): ").strip().lower()
if save_choice == 'y':
    summary_filename = f"income_summary_{helpers.get_current_date()}.txt"
    # ... creates formatted report and saves to file
```

### Outstanding Payments Export (Lines 431-463):
```python
save_choice = input("\nSave this list to file? (y/n): ").strip().lower()
if save_choice == 'y':
    list_filename = f"outstanding_payments_{helpers.get_current_date()}.txt"
    # ... creates formatted report and saves to file
```

**Feature:** Files are automatically named with current date for easy organization.

---

## 6.10 Net Balance Calculation

**Description:** The Monthly Financial Summary automatically calculates net balance (Income - Outstanding) to provide a clear financial overview.

**Location:** `accountant.py`, Line 528

**Source Code:**
```python
net_balance = monthly_income - monthly_outstanding
```

**Display:** Shown in the monthly financial summary report to indicate overall financial position.

---

## 6.11 Modular Helper Functions Architecture

**Description:** The system uses a modular design with reusable helper functions in a separate module, promoting code reusability, maintainability, and separation of concerns.

**Location:** `helpers.py`

**Benefits:**
- Single Responsibility Principle: Each function has one clear purpose
- Code Reusability: Functions can be used across multiple modules
- Easy Maintenance: Changes to utility functions affect all using modules
- Testing: Helper functions can be tested independently

**Key Helper Functions:**
- `read_file_data()` - File reading operations
- `write_file_data()` - File writing operations
- `append_to_file()` - File appending operations
- `validate_date()` - Date validation
- `validate_amount()` - Amount validation
- `validate_id()` - ID validation
- `get_next_id()` - ID generation
- `parse_payment_record()` - Data parsing
- `format_payment_record()` - Data formatting
- `compare_dates()` - Date comparison
- `get_current_date()` - Current date retrieval
- `format_currency()` - Currency formatting

---

## 6.12 Comprehensive Error Handling

**Description:** All file operations and user inputs are wrapped in try-except blocks with user-friendly error messages, preventing system crashes and improving user experience.

**Location:** Throughout all modules

**Example from `helpers.py` (Lines 18-26):**
```python
try:
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        return [line.strip() for line in lines if line.strip()]
except FileNotFoundError:
    return []
except IOError as e:
    print(f"Error reading file {filename}: {str(e)}")
    return []
```

**Benefit:** System gracefully handles errors without crashing, providing informative messages to users.

---

## 6.13 Data Record Parsing and Formatting

**Description:** Utility functions for converting between string records (stored in files) and dictionary objects (used in code), ensuring consistent data handling.

**Location:** `helpers.py`, Lines 157-200

**Source Code:**

### Parse Record (Lines 157-179):
```python
def parse_payment_record(record):
    """
    Parse a payment record string into a dictionary.
    """
    parts = record.split(constants.FIELD_SEPARATOR)
    if len(parts) < 7:
        return None
    
    return {
        'payment_id': parts[0].strip(),
        'property_id': parts[1].strip(),
        'tenant_id': parts[2].strip(),
        'amount': parts[3].strip(),
        'payment_date': parts[4].strip(),
        'status': parts[5].strip(),
        'due_date': parts[6].strip()
    }
```

### Format Record (Lines 182-200):
```python
def format_payment_record(payment_dict):
    """
    Format a payment dictionary into a record string.
    """
    return constants.FIELD_SEPARATOR.join([
        payment_dict.get('payment_id', ''),
        payment_dict.get('property_id', ''),
        payment_dict.get('tenant_id', ''),
        payment_dict.get('amount', ''),
        payment_dict.get('payment_date', ''),
        payment_dict.get('status', ''),
        payment_dict.get('due_date', '')
    ])
```

**Benefit:** Simplifies data conversion between storage format and programmatic format.

---

## 6.14 Property Existence Verification

**Description:** Before recording a payment, the system verifies that the property ID exists in the properties file, ensuring data integrity and preventing invalid references.

**Location:** `accountant.py`, Lines 27-37

**Source Code:**
```python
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
```

**Benefit:** Prevents orphaned payment records with invalid property references.

---

## 6.15 Automatic Status Recalculation on Update

**Description:** When updating payment dates or due dates, the system automatically recalculates the payment status to ensure consistency.

**Location:** `accountant.py`, Lines 156-160, 171-174

**Source Code Example (Payment Date Update):**
```python
if helpers.validate_date(new_date):
    payment_to_update['payment_date'] = new_date
    # Recalculate status based on new payment date
    if helpers.compare_dates(new_date, payment_to_update['due_date']) > 0:
        payment_to_update['status'] = constants.OVERDUE
    elif payment_to_update['status'] == constants.OVERDUE:
        payment_to_update['status'] = constants.PAID
```

**Benefit:** Ensures payment status always reflects current date relationships.

---

## 6.16 Constants Management

**Description:** All system constants (file names, status values, separators, date formats) are centralized in a constants module, making configuration changes easy and maintaining consistency.

**Location:** `constants.py`

**Source Code:**
```python
# File names for data storage
PAYMENTS_FILE = "payments.txt"
PROPERTIES_FILE = "properties.txt"
TENANTS_FILE = "tenants.txt"
FINANCIAL_SUMMARY_FILE = "financial_summary.txt"

# Payment status constants
PAID = "PAID"
OUTSTANDING = "OUTSTANDING"
OVERDUE = "OVERDUE"

# Data field separators
FIELD_SEPARATOR = "|"
RECORD_SEPARATOR = "\n"

# Date format
DATE_FORMAT = "%Y-%m-%d"
```

**Benefit:** Single point of configuration, easy to modify system-wide settings.

---

## Summary

These additional features enhance the system by:
1. **Reducing manual errors** through automation (ID generation, status calculation)
2. **Improving data integrity** through comprehensive validation
3. **Enhancing user experience** through helpful utilities (auto-fill, currency formatting)
4. **Providing valuable insights** through calculations (days overdue, net balance)
5. **Ensuring system reliability** through error handling and file management
6. **Promoting maintainability** through modular architecture

All these features work together to create a robust, user-friendly, and reliable hotel reservation management system.
