"""
Helper functions for file operations, validation, and common utilities.
"""

from datetime import datetime
import constants

def read_file_data(filename):
    """
    Read data from a text file.
    
    Args:
        filename (str): Name of the file to read
        
    Returns:
        list: List of lines from the file, empty list if file doesn't exist or error occurs
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            return [line.strip() for line in lines if line.strip()]
    except FileNotFoundError:
        return []
    except IOError as e:
        print(f"Error reading file {filename}: {str(e)}")
        return []


def write_file_data(filename, data_list):
    """
    Write data to a text file.
    
    Args:
        filename (str): Name of the file to write
        data_list (list): List of strings to write to file
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for line in data_list:
                file.write(line + constants.RECORD_SEPARATOR)
        return True
    except IOError as e:
        print(f"Error writing to file {filename}: {str(e)}")
        return False


def append_to_file(filename, data):
    """
    Append a single line to a text file.
    
    Args:
        filename (str): Name of the file to append to
        data (str): String to append to file
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(data + constants.RECORD_SEPARATOR)
        return True
    except IOError as e:
        print(f"Error appending to file {filename}: {str(e)}")
        return False


def validate_date(date_string):
    """
    Validate if a string is a valid date in YYYY-MM-DD format.
    
    Args:
        date_string (str): Date string to validate
        
    Returns:
        bool: True if valid date, False otherwise
    """
    try:
        datetime.strptime(date_string, constants.DATE_FORMAT)
        return True
    except ValueError:
        return False


def validate_amount(amount_string):
    """
    Validate if a string represents a valid positive number.
    
    Args:
        amount_string (str): String to validate
        
    Returns:
        float: Valid amount if positive number, -1.0 if invalid
    """
    try:
        amount = float(amount_string)
        if amount > 0:
            return amount
        else:
            return -1.0
    except ValueError:
        return -1.0


def validate_id(id_string, id_type="ID"):
    """
    Validate if a string represents a valid ID (non-empty alphanumeric).
    
    Args:
        id_string (str): String to validate
        id_type (str): Type of ID for error message
        
    Returns:
        bool: True if valid ID, False otherwise
    """
    if not id_string or not id_string.strip():
        return False
    if id_string.strip().replace('-', '').replace('_', '').isalnum():
        return True
    return False


def get_next_id(filename, id_prefix):
    """
    Generate the next unique ID for a record type.
    
    Args:
        filename (str): File to search for existing IDs
        id_prefix (str): Prefix for the ID ( "PAY", "TEN")
        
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


def parse_payment_record(record):
    """
    Parse a payment record string into a dictionary.
    
    Args:
        record (str): Payment record string
        
    Returns:
        dict: Dictionary with payment fields, None if invalid format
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


def format_payment_record(payment_dict):
    """
    Format a payment dictionary into a record string.
    
    Args:
        payment_dict (dict): Payment dictionary
        
    Returns:
        str: Formatted payment record string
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


def get_current_date():
    """
    Get current date in YYYY-MM-DD format.
    
    Returns:
        str: Current date string
    """
    return datetime.now().strftime(constants.DATE_FORMAT)


def format_currency(amount):
    """
    Format amount as currency string.
    
    Args:
        amount (float): Amount to format
        
    Returns:
        str: Formatted currency string
    """
    return f"RM {amount:,.2f}"
