import streamlit as st
import pandas as pd
import csv
import os

# --- Configuration ---
# Define the file path for data storage
DATA_FILE = "student_data.csv"
# Define the headers/fields for the CSV file
FIELD_NAMES = ["Student_ID", "Name", "Age", "Gender", "GPA"]


#--- Helper Functions ---

def initialize_csv():
    """Checks if the CSV file exists and creates it with headers if it doesn't."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()

def save_record(data):
    """Appends a new student record to the CSV file."""
    initialize_csv()    # Ensure file and headers exist
    try:
        with open(DATA_FILE, "a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writerow(data)
        return True
    except Exception as e:
        st.error(f"Error saving record: {e}")
        return False

def delete_record(data):
    """Deletes a student record from the CSV file."""
    initialize_csv()
    try:
        with open(DATA_FILE, "a", newline="") as file:
            for i in file:
                if i in data:
                    del data[i]

    except Exception as e:
        st.error(f"Error deleting record: {e}")
#--- Streamlit UI Components ---

def app():
    """Main function to run the Streamlit application."""
    st.set_page_config(
        page_title="College Student Dashboard",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    st.title("College Student Data Tracker")
    st.markdown("---")
    st.subheader("Add New Student Record")

    # Use a Streamlit form for cleaner input management and atomic submission
    with st.form(key="student_form"):

        # UI Input Fields
        col1, col2 = st.columns(2)

        with col1:
            student_id = st.text_input("Student ID",
                                       max_chars=10,
                                       key="student_id"
                                       )
        with col2:
            name = st.text_input("Student Name",
                                 key="name"
                                 )

        age = st.number_input("Age",
                              min_value=0,
                              max_value=100,
                              key="age")
        gender = st.selectbox(
            "Gender",
            options=["Male", "Female"],
            key="gender"
        )
        gpa = st.number_input("GPA",
                              min_value=0.0,

                              max_value=10.0,
                              step=0.01,
                              format="%.2f",
                              key="gpa"
                              )

        st.markdown("---")
        # Form submission button
        submit_button = st.form_submit_button(label="Submit")

        # --- Handle_Submission ---
        if submit_button:
            if student_id and name and age and gpa is not None:
                record = {
                    "Student_ID": student_id.strip(),
                    "Name": name.strip(),
                    "Age": age,
                    "Gender": gender.strip(),
                    "GPA": gpa
                }

                if save_record(record):
                    st.success(f"Successfully saved record!")
                    # Clear inputs if needed (Streamlit forms often handle this naturally)

            else:
                st.error("Please fill in all required fields.")

    st.markdown("---")
    st.subheader("All Stored Records")

    # Display the stored data (Read operation)
    try:
        # Read the data from the CSV file into a Pandas DataFrame
        df = pd.read_csv(DATA_FILE)

        st.info(f"Total Records: {len(df)}")

        # Display the DataFrame in Streamlit
        st.dataframe(df, use_container_width=True)

    except FileNotFoundError:
        st.warning("No records found yet. Submit a student record above to create the file.")
    except pd.errors.EmptyDataError:
        st.warning("The records file is empty. Add the first record!")

if __name__ == "__main__":
    app()







