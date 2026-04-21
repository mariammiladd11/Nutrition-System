import tkinter as tk
from tkinter import messagebox
import mysql.connector
from mysql.connector import Error

def create_connection():
    """ Create a database connection. """
    connection = None
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',  # replace with your MySQL username
            password='memes11',  # replace with your MySQL password
            database='fit'
        )
        return connection
    except Error as e:
        messagebox.showerror("Database Error", f"The error '{e}' occurred")
        return None

def register_user(username, password):
    """ Register a new user. """
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            connection.commit()
            messagebox.showinfo("Success", "User registered successfully")
        except Error as e:
            messagebox.showerror("Registration Error", f"The error '{e}' occurred")
        finally:
            cursor.close()
            connection.close()

def login_user(username, password):
    """ Log in an existing user. """
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
        user = cursor.fetchone()
        if user:
            messagebox.showinfo("Success", "Login successful")
            return True  # Return True if login is successful
        else:
            messagebox.showerror("Login Error", "Invalid username or password")
            return False  # Return False if login fails
        cursor.close()
        connection.close()

def register():
    """ Handle registration. """
    username = reg_username_entry.get()
    password = reg_password_entry.get()
    if username and password:
        register_user(username, password)
    else:
        messagebox.showwarning("Input Error", "Please fill out all fields")

def login():
    """ Handle login. """
    username = login_username_entry.get()
    password = login_password_entry.get()
    if username and password:
        if login_user(username, password):
            global logged_in_username
            logged_in_username = username  # Store the logged-in username
            messagebox.showinfo("Welcome", f"Welcome, {username}!")
            remove_login_register_frames()  # Remove frames after login
            show_data_entry()  # Show height and weight fields
        else:
            messagebox.showwarning("Input Error", "Please check your credentials")
    else:
        messagebox.showwarning("Input Error", "Please fill out all fields")

def remove_login_register_frames():
    """ Remove the registration and login frames. """
    register_frame.destroy()
    login_frame.destroy()

def show_data_entry():
    """ Show the data entry section. """
    data_frame.pack(pady=10)

def adding():
    """ Handle height and weight data submission. """
    height = height_entry.get()
    weight = weight_entry.get()
    if height and weight:
        add_data(height, weight)
        height_entry.delete(0, tk.END)  # Clear the height entry
        weight_entry.delete(0, tk.END)  # Clear the weight entry
    else:
        messagebox.showwarning("Input Error", "Please fill out all fields")

def add_data(height, weight):
    """ Add height and weight data to the database. """
    connection = create_connection()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("UPDATE users SET height=%s, weight=%s WHERE username=%s", 
                           (height, weight, logged_in_username))
            connection.commit()
            messagebox.showinfo("Success", "Data added successfully")
        except Error as e:
            messagebox.showerror("Data Error", f"The error '{e}' occurred")
        finally:
            cursor.close()
            connection.close()

# Main application window
main_win = tk.Tk()
main_win.title("User Login System")
main_win.geometry("400x400")
main_win.configure(bg="#f0f0f0")  # Light background color

# Registration Section
register_frame = tk.Frame(main_win, bg="#f0f0f0")
register_frame.pack(pady=10)

tk.Label(register_frame, text="Register", bg="#f0f0f0", font=("Helvetica", 16)).grid(row=0, columnspan=2, pady=5)
tk.Label(register_frame, text="Username:", bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5)
reg_username_entry = tk.Entry(register_frame)
reg_username_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(register_frame, text="Password:", bg="#f0f0f0").grid(row=2, column=0, padx=10, pady=5)
reg_password_entry = tk.Entry(register_frame, show='*')
reg_password_entry.grid(row=2, column=1, padx=10, pady=5)

button_register = tk.Button(register_frame, text="Register", command=register, bg="#4CAF50", fg="white")
button_register.grid(row=3, columnspan=2, pady=10)

# Login Section
login_frame = tk.Frame(main_win, bg="#f0f0f0")
login_frame.pack(pady=10)

tk.Label(login_frame, text="Login", bg="#f0f0f0", font=("Helvetica", 16)).grid(row=0, columnspan=2, pady=5)
tk.Label(login_frame, text="Username:", bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5)
login_username_entry = tk.Entry(login_frame)
login_username_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(login_frame, text="Password:", bg="#f0f0f0").grid(row=2, column=0, padx=10, pady=5)
login_password_entry = tk.Entry(login_frame, show='*')
login_password_entry.grid(row=2, column=1, padx=10, pady=5)

button_login = tk.Button(login_frame, text="Login", command=login, bg="#2196F3", fg="white")
button_login.grid(row=3, columnspan=2, pady=10)

# Data Entry Section (initially hidden)
data_frame = tk.Frame(main_win, bg="#f0f0f0")

tk.Label(data_frame, text="Height (cm):", bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=5)
height_entry = tk.Entry(data_frame)
height_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(data_frame, text="Weight (kg):", bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=5)
weight_entry = tk.Entry(data_frame)
weight_entry.grid(row=1, column=1, padx=10, pady=5)

button_submit = tk.Button(data_frame, text="Add Data", command=adding, bg="#4CAF50", fg="white")
button_submit.grid(row=2, columnspan=2, pady=10)

# Store the logged-in username
logged_in_username = None

main_win.mainloop()
