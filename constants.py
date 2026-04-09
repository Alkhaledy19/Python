"""
Constants used throughout the rental management system.
"""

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

# Tax rate (percentage)
TAX_RATE = 6.0

# File headers for formatted output
PAYMENT_HEADER = "Payment ID | Property ID | Tenant ID | Amount | Payment Date | Status | Due Date"
TENANT_HEADER = "Tenant ID | Name | Email | Phone | Property ID"
PROPERTY_HEADER = "Property ID | Address | Monthly Rent | Status"
