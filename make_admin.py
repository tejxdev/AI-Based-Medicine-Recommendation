import sqlite3
from auth_utils import set_admin_status, get_user_id

# Replace 'your_username' with the actual username you want to make admin
username = 'your_username'  # Change this to the username

user_id = get_user_id(username)
if user_id:
    set_admin_status(user_id, 1)  # Set to admin
    print(f"User {username} is now admin.")
else:
    print(f"User {username} not found.")