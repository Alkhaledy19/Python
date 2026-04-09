# Rental Property Management System - Accountant Module

## Overview
This is a Python-based rental property management system with an Accountant module for managing rental payments and generating financial reports. The system is built using modular functions, file handling, and a command-line interface.

## System Requirements
- Python 3.x
- No external libraries required (uses only built-in Python modules)

## Features

### Accountant Module
1. **Record Rental Payment**
   - Record new rental payments with property ID, tenant ID, amount, dates
   - Automatic status calculation (PAID, OUTSTANDING, OVERDUE)
   - Payment ID auto-generation

2. **Update Rental Payment**
   - Update payment amount, dates, or status
   - Automatic status recalculation based on dates

3. **Generate Income Summary**
   - View total income from all paid payments
   - Detailed list of paid payments
   - Option to save summary to file

4. **Generate Outstanding Payments List**
   - List all unpaid/overdue payments
   - Calculate days overdue
   - Total outstanding amount
   - Option to save list to file

5. **Generate Monthly Financial Summary**
   - Monthly income summary
   - Outstanding payments for the month
   - Net balance calculation
   - Detailed payment breakdowns
   - Automatic saving to financial summary file

## File Structure
```
.
├── main.py              # Main entry point and menu system
├── accountant.py        # Accountant module functions
├── helpers.py           # Helper functions for file operations and validation
├── constants.py         # System constants and configuration
├── payments.txt         # Payment records (auto-created)
├── properties.txt       # Property records (auto-created)
├── tenants.txt          # Tenant records (auto-created)
└── financial_summary.txt # Financial summary records (auto-created)
```

## Data File Format
All data files use pipe-separated values (|) format:

### Payments Format
```
PAYMENT_ID|PROPERTY_ID|TENANT_ID|AMOUNT|PAYMENT_DATE|STATUS|DUE_DATE
```

### Example Payment Record
```
PAY0001|PROP0001|TEN0001|1500.00|2024-01-15|PAID|2024-01-10
```

## How to Run
1. Ensure Python 3.x is installed
2. Navigate to the project directory
3. Run the main program:
   ```bash
   python main.py
   ```
4. Select role (1 for Accountant)
5. Navigate through menu options

## Usage Examples

### Recording a Payment
1. Select Accountant role
2. Choose "1. Record Rental Payment"
3. Enter property ID, tenant ID, amount, dates
4. Payment will be recorded automatically

### Generating Reports
1. Select Accountant role
2. Choose appropriate report option (3, 4, or 5)
3. Follow prompts to generate report
4. Option to save report to file

## Validation and Error Handling
- Input validation for all user inputs
- Date format validation (YYYY-MM-DD)
- Amount validation (positive numbers only)
- ID validation (alphanumeric)
- File operation error handling
- User-friendly error messages

## Data Storage
- All data stored in text files
- No database required
- Files are auto-created on first run
- Data persists between sessions

## Constants
- Tax rate: 6.0% (defined in constants.py)
- Date format: YYYY-MM-DD
- Field separator: | (pipe)
- Payment statuses: PAID, OUTSTANDING, OVERDUE

## Programming Practices
- Modular function design
- Comprehensive error handling
- Input validation
- Consistent naming conventions
- Code comments
- Proper indentation

## Notes
- System requires properties and tenants to exist before recording payments
- Payment IDs are auto-generated (PAY0001, PAY0002, etc.)
- Status is automatically calculated based on payment and due dates
- All monetary values displayed in RM (Ringgit Malaysia) format

## Future Enhancements
- Additional roles (Property Manager, Tenant)
- Property and tenant management
- Advanced reporting features
- Data export capabilities
