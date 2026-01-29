import streamlit as st
import pandas as pd
from datetime import datetime
import os

# --- 1. CONFIGURATION & STYLING ---
st.set_page_config(
    page_title="BoltDraft Services",  # UPDATED NAME
    page_icon="⚡",                  # Updated Icon to match 'Bolt'
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to hide default Streamlit elements for a cleaner look
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# --- 2. BACKEND LOGIC (File Handling) ---
FILE_NAME = "boltdraft_inquiries.csv" # Updated filename

def save_inquiry(service, name, email, details):
    """Saves the user inquiry to a CSV file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_data = {
        "Date": [timestamp],
        "Service": [service],
        "Name": [name],
        "Email": [email],
        "Details": [details]
    }
    df = pd.DataFrame(new_data)
    
    # Append to CSV (create if doesn't exist)
    if not os.path.isfile(FILE_NAME):
        df.to_csv(FILE_NAME, index=False)
    else:
        df.to_csv(FILE_NAME, mode='a', header=False, index=False)

# --- 3. UI: SIDEBAR ---
with st.sidebar:
    st.title("⚡ BoltDraft") # UPDATED HEADER
    st.write("Fast, reliable education services.")
    st.write("---")
    menu = st.radio("Navigation", ["Home", "Services", "Admin Panel"])
    st.write("---")
    st.info("Select a service to draft your future!")

# --- 4. UI: MAIN CONTENT ---

if menu == "Home":
    st.title("Welcome to BoltDraft ⚡") # UPDATED TITLE
    st.markdown("### Accelerate your learning journey.")
    st.write("We connect students with top-tier educators and counselors at lightning speed.")
    
    # Hero Section with Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric(label="Drafts Completed", value="5,000+")
    col2.metric(label="Active Tutors", value="120+")
    col3.metric(label="Speed Rating", value="99%")
    
    st.write("---")
    st.subheader("Select a Service")
    
    # Service Cards (using columns)
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.header("📐")
        st.subheader("Math Tutoring")
        st.write("Algebra, Calculus, and Statistics support.")
        if st.button("Select Math", key="btn_math"):
            st.session_state['selected_service'] = "Math Tutoring"
            st.rerun() # Force reload to show form

    with c2:
        st.header("🧬")
        st.subheader("Science Prep")
        st.write("Biology, Chemistry, and Physics labs.")
        if st.button("Select Science", key="btn_sci"):
            st.session_state['selected_service'] = "Science Prep"
            st.rerun()

    with c3:
        st.header("📝")
        st.subheader("Essay Review")
        st.write("College application essay editing.")
        if st.button("Select Essay", key="btn_essay"):
            st.session_state['selected_service'] = "Essay Review"
            st.rerun()

    # --- THE QUERY FORM (Conditionally Rendered) ---
    if 'selected_service' in st.session_state:
        st.write("---")
        st.markdown(f"## 📝 BoltDraft Request: **{st.session_state['selected_service']}**")
        
        with st.form("inquiry_form", clear_on_submit=True):
            name = st.text_input("Full Name")
            email = st.text_input("Email Address")
            details = st.text_area("Tell us about your needs...")
            
            submitted = st.form_submit_button("Submit Request")
            
            if submitted:
                if name and email and details:
                    save_inquiry(st.session_state['selected_service'], name, email, details)
                    st.success(f"✅ BoltDraft received your request for {st.session_state['selected_service']}!")
                    st.balloons()
                else:
                    st.error("⚠️ Please fill in all fields.")

elif menu == "Services":
    st.title("BoltDraft Service Catalog")
    st.table(pd.DataFrame({
        "Service": ["Math Tutoring", "Science Prep", "Essay Review", "Coding Bootcamp"],
        "Duration": ["1 Hour", "1.5 Hours", "Per Essay", "8 Weeks"],
        "Price": ["$40", "$50", "$30", "$500"]
    }))

elif menu == "Admin Panel":
    st.title("🔒 BoltDraft Admin")
    password = st.text_input("Enter Admin Password", type="password")
    
    if password == "admin123":
        st.success("Access Granted")
        if os.path.isfile(FILE_NAME):
            st.subheader("Recent Inquiries")
            df = pd.read_csv(FILE_NAME)
            st.dataframe(df)
            
            # Download button for CSV
            with open(FILE_NAME, "rb") as file:
                st.download_button(
                    label="Download Data as CSV",
                    data=file,
                    file_name="boltdraft_inquiries.csv",
                    mime="text/csv"
                )
        else:
            st.warning("No inquiries received yet.")
    elif password:
        st.error("Incorrect Password")
