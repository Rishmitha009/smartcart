# config.py
# ------------------------------------
# This file holds all configurations
# like Secret Key, Database connection
# details, Email settings, Razorpay keys etc.
# ------------------------------------

SECRET_KEY = "abc123"   # used for sessions

# MySQL Database Configuration
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "root"  # keep empty if no password
DB_NAME = "smartcart"

# Email SMTP Settings
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'rishmithareddy9@gmail.com'
MAIL_PASSWORD = 'fuip rmez uxyo rekw'   # Gmail App Password

RAZORPAY_KEY_ID = "rzp_test_SJtD9eGtXG8fVf"
RAZORPAY_KEY_SECRET = "52rVYUuxs3UB0KJWQ2dOmASt"
