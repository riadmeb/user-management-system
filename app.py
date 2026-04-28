import streamlit as st
import pandas as pd
import datetime
from database import add_student, get_all_students, update_student, delete_student

# --- Page Setup ---
st.set_page_config(page_title="User Management System", layout="wide")

# --- Notification System ---
# Logic to handle toast messages after reruns
if "toast_message" in st.session_state:
    st.toast(st.session_state.toast_message, icon="✅")
    del st.session_state.toast_message

# Keep track of the current page in session state
if "page" not in st.session_state:
    st.session_state.page = "Add User"

# --- Input Validation ---
# Ensure name fields don't contain numbers
def validate_name(text):
    return not any(char.isdigit() for char in text) and len(text) > 0

# Check phone for valid characters only
def validate_phone(text):
    clean_phone = text.replace(" ", "").replace("+", "").replace("-", "")
    return clean_phone.isdigit() and len(clean_phone) > 0

# --- Dialogs ---
@st.dialog("Confirm Deletion")
def confirm_delete(user_id, name):
    st.warning(f"Are you sure you want to permanently delete {name}?")
    if st.button("Yes, Delete"):
        delete_student(user_id)
        st.session_state.toast_message = "User deleted successfully!"
        st.rerun()

@st.dialog("Confirm Update")
def confirm_update(user_id, updated_data):
    st.write("Are you sure you want to save these changes?")
    if st.button("Yes, Save"):
        update_student(user_id, updated_data)
        st.session_state.toast_message = "User updated successfully!"
        st.rerun()

# --- Sidebar Navigation ---
st.sidebar.title("Main Menu")

# Buttons to switch pages
if st.sidebar.button("➕ Add User", use_container_width=True, type="primary" if st.session_state.page == "Add User" else "secondary"):
    st.session_state.page = "Add User"

if st.sidebar.button("📋 View Users", use_container_width=True, type="primary" if st.session_state.page == "View Users" else "secondary"):
    st.session_state.page = "View Users"

if st.sidebar.button("⚙️ Update/Delete", use_container_width=True, type="primary" if st.session_state.page == "Update/Delete" else "secondary"):
    st.session_state.page = "Update/Delete"

# Current page tracker
choice = st.session_state.page

# --- App Logic ---
st.title("👥 User Management System")

if choice == "Add User":
    st.subheader("Add New User")
    with st.form(key='user_form'):
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        birth_date = st.date_input("Birth Date", min_value=datetime.date(1900, 1, 1), max_value=datetime.date.today())
        birth_place = st.text_input("Birth Place")
        phone = st.text_input("Phone Number")
        submit_button = st.form_submit_button(label='Save User')

    if submit_button:
        if not validate_name(first_name) or not validate_name(last_name):
            st.error("Invalid Name: Please do not include numbers in the name/last name.")
        elif not validate_phone(phone):
            st.error("Invalid Phone: Please enter a valid number (no letters allowed).")
        elif not birth_place:
            st.warning("Please fill in the Birth Place.")
        else:
            try:
                add_student(first_name, last_name, birth_date, birth_place, phone)
                st.session_state.toast_message = f"User {first_name} added successfully!"
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")

elif choice == "View Users":
    st.subheader("📋 User List")
    users_data = get_all_students()
    
    if not users_data:
        st.info("No users found in the database.")
    else:
        df = pd.DataFrame(users_data)
        
        # Hide the database ID column before rendering the dataframe
        if '_id' in df.columns:
            df = df.drop(columns=['_id'])
            
        df = df.astype(str) # Convert to strings for display
        
        with st.container():
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                search_query = st.text_input("Search", placeholder="Type a keyword...", label_visibility="collapsed")
            with col2:
                search_by = st.selectbox("Search By", ["All", "First Name", "Last Name", "Phone", "Birth Place", "Birth Date"], label_visibility="collapsed")
            with col3:
                search_button = st.button("Search", use_container_width=True)

        filtered_df = df
        
        # Search logic
        if search_button and search_query:
            if search_by == "All":
                mask = df.apply(lambda row: row.astype(str).str.contains(search_query, case=False).any(), axis=1)
                filtered_df = df[mask]
            else:
                col_map = {"First Name": "first_name", "Last Name": "last_name", "Phone": "phone", "Birth Place": "birth_place", "Birth Date": "birth_date"}
                field = col_map.get(search_by)
                if field and field in df.columns:
                    filtered_df = df[df[field].str.contains(search_query, case=False, na=False)]

        if not filtered_df.empty:
            st.caption(f"Found {len(filtered_df)} result(s)")
            st.data_editor(filtered_df, use_container_width=True, hide_index=True, disabled=True)
        else:
            st.warning("No matches found.")

elif choice == "Update/Delete":
    st.subheader("⚙️ Manage Users")
    users = list(get_all_students())
    
    if not users:
        st.info("No users found in the database.")
    else:
        user_options = {f"{u['first_name']} {u['last_name']} (Phone: {u['phone']})": u for u in users}
        selected_option = st.selectbox("Select a user:", options=list(user_options.keys()), index=None, placeholder="Click here...")
        
        if selected_option:
            selected_user = user_options[selected_option]
            user_id = selected_user['_id']
            
            # Parse date string to datetime object
            try:
                stored_date = datetime.datetime.strptime(str(selected_user.get('birth_date', '')), '%Y-%m-%d').date()
            except:
                stored_date = datetime.date.today()
            
            with st.expander("📝 Update User Information", expanded=True):
                with st.form("update_form"):
                    col1, col2 = st.columns(2)
                    with col1:
                        new_first = st.text_input("First Name", value=selected_user.get('first_name', ''))
                        new_phone = st.text_input("Phone", value=selected_user.get('phone', ''))
                    with col2:
                        new_last = st.text_input("Last Name", value=selected_user.get('last_name', ''))
                        new_birth_date = st.date_input("Birth Date", value=stored_date)
                    
                    new_birth_place = st.text_input("Birth Place", value=selected_user.get('birth_place', ''))
                    
                    if st.form_submit_button("Save Changes"):
                        if not validate_name(new_first) or not validate_name(new_last):
                            st.error("Invalid Name: Please do not include numbers.")
                        elif not validate_phone(new_phone):
                            st.error("Invalid Phone: Only numbers/symbols allowed.")
                        else:
                            confirm_update(user_id, {
                                "first_name": new_first,
                                "last_name": new_last,
                                "phone": new_phone,
                                "birth_date": str(new_birth_date),
                                "birth_place": new_birth_place
                            })

            st.divider()
            if st.button("Delete User", type="primary"):
                confirm_delete(user_id, f"{selected_user.get('first_name')} {selected_user.get('last_name')}")