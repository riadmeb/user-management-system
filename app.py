import streamlit as st
import datetime  # Import for date validation
from database import add_student 

# Page Configuration
st.set_page_config(page_title="User Management System", layout="wide")

st.title("User Management System")

# Sidebar Navigation
menu = ["Add User", "View Users", "Update/Delete"]
choice = st.sidebar.selectbox("Menu", menu)

# --- Add User Section ---
if choice == "Add User":
    st.subheader("Add New User")
    with st.form(key='user_form'):
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        
        # Date input restricted to not allow dates before 2016
        birth_date = st.date_input("Birth Date", min_value=datetime.date(2016, 1, 1))
        
        birth_place = st.text_input("Birth Place")
        phone = st.text_input("Phone Number")
        submit_button = st.form_submit_button(label='Save User')

    if submit_button:
        # Basic validation: Ensure fields are not empty
        if first_name and last_name and phone:
            # Call the function to save data to the database
            try:
                add_student(first_name, last_name, birth_date, birth_place, phone)
                st.success(f"User {first_name} {last_name} saved successfully!")
            except Exception as e:
                st.error(f"An error occurred: {e}")
        else:
            st.warning("Please fill in all required fields.")

# --- View Users Section ---
elif choice == "View Users":
    st.subheader("User List") 
    st.write("Here, user data will be displayed from the MongoDB database.")

# --- Update/Delete Section ---
elif choice == "Update/Delete":
    st.subheader("Manage Users")
    st.write("Tools for updating or deleting users will appear here.")