"""Copy this file to config.py and fill in your own values.

config.py is listed in .gitignore and must never be committed.
"""


class Config:
    SECRET_KEY = "change-me-to-a-long-random-string"

    MYSQL_HOST = "localhost"
    MYSQL_USER = "root"
    MYSQL_PASSWORD = ""
    MYSQL_DB = "pythonlogin"

    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = "your-address@gmail.com"
    MAIL_PASSWORD = "your-app-password"
