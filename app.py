import streamlit as st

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
        birth_date = st.date_input("Birth Date")
        birth_place = st.text_input("Birth Place")
        phone = st.text_input("Phone Number")
        submit_button = st.form_submit_button(label='Save User')

    if submit_button:
        # Here we will later add validation and database connection
        st.success("Data received (will link to DB later)")

# --- View Users Section ---
elif choice == "View Users":
    st.subheader("User List")
    st.write("Here, user data will be displayed from the MongoDB database.")

# --- Update/Delete Section ---
elif choice == "Update/Delete":
    st.subheader("Manage Users")
    st.write("Tools for updating or deleting users will appear here.")