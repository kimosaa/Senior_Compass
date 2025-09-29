# Senior_Compass
Senior_Compass
import streamlit as st
import pandas as pd
import numpy as np
import datetime
import json
import time
from datetime import timedelta
import plotly.graph_objects as go
import plotly.express as px
from PIL import Image
import requests
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="Senior Compass",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for senior-friendly design
st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        color: #2E86AB;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .section-header {
        font-size: 2.5rem;
        color: #2E86AB;
        margin: 1rem 0;
        font-weight: bold;
    }
    .big-button {
        font-size: 1.8rem !important;
        height: 80px !important;
        margin: 10px 0;
        padding: 20px;
    }
    .emergency-button {
        background-color: #FF6B6B !important;
        color: white !important;
        font-size: 2rem !important;
        height: 100px !important;
    }
    .medication-alert {
        background-color: #FFE66D;
        padding: 20px;
        border-radius: 10px;
        border-left: 6px solid #FF6B6B;
        margin: 10px 0;
    }
    .appointment-alert {
        background-color: #95E1D3;
        padding: 20px;
        border-radius: 10px;
        border-left: 6px solid #2E86AB;
        margin: 10px 0;
    }
    .large-text {
        font-size: 1.4rem;
    }
    .contact-card {
        background-color: #F7F9FC;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        border: 2px solid #2E86AB;
    }
</style>
""", unsafe_allow_html=True)

class SeniorCompassApp:
    def __init__(self):
        self.load_data()
        
    def load_data(self):
        """Load data from session state or initialize"""
        if 'medications' not in st.session_state:
            st.session_state.medications = []
        
        if 'appointments' not in st.session_state:
            st.session_state.appointments = []
            
        if 'contacts' not in st.session_state:
            # Initialize with sample contact
            st.session_state.contacts = [
                {
                    'name': 'Marlis',
                    'phone': '017685623229',
                    'relationship': 'Family'
                }
            ]
            
        if 'vitals' not in st.session_state:
            st.session_state.vitals = []
            
        if 'passwords' not in st.session_state:
            st.session_state.passwords = {}
            
        if 'photos' not in st.session_state:
            st.session_state.photos = []

    def save_data(self):
        """Save data (in Streamlit, we use session state)"""
        # Data persists in session state during the session
        pass

    def check_medication_reminders(self):
        """Check for due medications"""
        due_meds = []
        current_time = datetime.datetime.now().time()
        
        for med in st.session_state.medications:
            for schedule_time in med.get('schedule', []):
                scheduled = datetime.datetime.strptime(schedule_time, "%H:%M").time()
                time_diff = abs(datetime.datetime.combine(datetime.date.today(), current_time) - 
                              datetime.datetime.combine(datetime.date.today(), scheduled))
                if time_diff.total_seconds() < 1800:  # 30 minutes
                    if not med.get('last_taken') or med['last_taken'].date() < datetime.date.today():
                        due_meds.append(med)
                        
        return due_meds

    def check_appointment_reminders(self):
        """Check for upcoming appointments"""
        upcoming = []
        now = datetime.datetime.now()
        
        for appt in st.session_state.appointments:
            appt_datetime = datetime.datetime.combine(
                appt['date'], 
                datetime.datetime.strptime(appt['time'], "%H:%M").time()
            )
            time_diff = (appt_datetime - now).total_seconds()
            if 0 < time_diff < 86400:  # Next 24 hours
                upcoming.append(appt)
                
        return upcoming

def main():
    app = SeniorCompassApp()
    
    # Header
    st.markdown('<div class="main-header">🧭 Senior Compass</div>', unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", [
        "🏠 Dashboard",
        "💊 Medications", 
        "📅 Appointments",
        "📞 Emergency Contacts",
        "❤️ Health Tracking",
        "🖼️ Photo Album",
        "🎮 Games & Activities",
        "🔒 Password Vault",
        "📍 Location Services"
    ])
    
    # Dashboard
    if page == "🏠 Dashboard":
        show_dashboard(app)
    elif page == "💊 Medications":
        show_medications(app)
    elif page == "📅 Appointments":
        show_appointments(app)
    elif page == "📞 Emergency Contacts":
        show_contacts(app)
    elif page == "❤️ Health Tracking":
        show_health_tracking(app)
    elif page == "🖼️ Photo Album":
        show_photos(app)
    elif page == "🎮 Games & Activities":
        show_games(app)
    elif page == "🔒 Password Vault":
        show_password_vault(app)
    elif page == "📍 Location Services":
        show_location_services(app)

def show_dashboard(app):
    """Main dashboard with alerts and quick actions"""
    st.markdown('<div class="section-header">Dashboard Overview</div>', unsafe_allow_html=True)
    
    # Check for alerts
    due_meds = app.check_medication_reminders()
    upcoming_appts = app.check_appointment_reminders()
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Medication alerts
        if due_meds:
            for med in due_meds:
                st.markdown(f"""
                <div class="medication-alert">
                    <h3>💊 Medication Reminder</h3>
                    <p class="large-text">Time to take: <strong>{med['name']}</strong></p>
                    <p class="large-text">Dosage: {med['dosage']}</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("✅ No medications due right now")
    
    with col2:
        # Appointment alerts
        if upcoming_appts:
            for appt in upcoming_appts:
                st.markdown(f"""
                <div class="appointment-alert">
                    <h3>📅 Appointment Reminder</h3>
                    <p class="large-text"><strong>{appt['title']}</strong></p>
                    <p class="large-text">Today at {appt['time']}</p>
                    <p class="large-text">Location: {appt['location']}</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("✅ No upcoming appointments")
    
    # Quick Actions
    st.markdown("---")
    st.markdown('<div class="section-header">Quick Actions</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📞 Emergency Call", key="emergency_dash", use_container_width=True, 
                    type="primary", help="Call emergency contacts"):
            show_emergency_call()
    
    with col2:
        if st.button("💊 Take Medication", key="meds_dash", use_container_width=True):
            st.session_state.page = "Medications"
            st.rerun()
    
    with col3:
        if st.button("📅 View Appointments", key="appts_dash", use_container_width=True):
            st.session_state.page = "Appointments"
            st.rerun()
    
    with col4:
        if st.button("❤️ Log Vitals", key="vitals_dash", use_container_width=True):
            st.session_state.page = "Health Tracking"
            st.rerun()
    
    # Recent Activity
    st.markdown("---")
    st.markdown('<div class="section-header">Recent Activity</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Today's Schedule")
        today = datetime.date.today()
        today_appts = [a for a in st.session_state.appointments if a['date'] == today]
        
        if today_appts:
            for appt in today_appts:
                st.write(f"⏰ {appt['time']} - {appt['title']}")
        else:
            st.write("No appointments scheduled for today")
    
    with col2:
        st.subheader("Health Summary")
        if st.session_state.vitals:
            latest_vitals = st.session_state.vitals[-1]
            st.write(f"Last recorded: {latest_vitals.get('type', 'N/A')}")
            st.write(f"Value: {latest_vitals.get('value', 'N/A')}")
        else:
            st.write("No health data recorded yet")

def show_medications(app):
    """Medication management"""
    st.markdown('<div class="section-header">💊 Medication Management</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Current medications
        st.subheader("Your Medications")
        
        if st.session_state.medications:
            for i, med in enumerate(st.session_state.medications):
                with st.expander(f"💊 {med['name']} - {med['dosage']}"):
                    st.write(f"**Schedule:** {', '.join(med['schedule'])}")
                    if med.get('last_taken'):
                        st.write(f"**Last taken:** {med['last_taken'].strftime('%Y-%m-%d %H:%M')}")
                    
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button(f"Mark as Taken", key=f"take_{i}"):
                            med['last_taken'] = datetime.datetime.now()
                            st.success(f"Marked {med['name']} as taken")
                            st.rerun()
                    
                    with col_b:
                        if st.button(f"Remove", key=f"remove_{i}"):
                            st.session_state.medications.pop(i)
                            st.rerun()
        else:
            st.info("No medications added yet")
    
    with col2:
        # Add new medication
        st.subheader("Add New Medication")
        
        with st.form("add_medication"):
            name = st.text_input("Medication Name", placeholder="e.g., Aspirin")
            dosage = st.text_input("Dosage", placeholder="e.g., 100mg")
            
            st.write("Schedule Times (24-hour format):")
            times = st.text_area("Enter times separated by commas", 
                               placeholder="e.g., 08:00, 13:00, 20:00")
            
            if st.form_submit_button("Add Medication", use_container_width=True):
                if name and dosage and times:
                    schedule = [t.strip() for t in times.split(',')]
                    st.session_state.medications.append({
                        'name': name,
                        'dosage': dosage,
                        'schedule': schedule,
                        'last_taken': None
                    })
                    st.success(f"Added {name} to medications")
                    st.rerun()
                else:
                    st.error("Please fill in all fields")

def show_appointments(app):
    """Appointment management"""
    st.markdown('<div class="section-header">📅 Appointment Management</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Current appointments
        st.subheader("Your Appointments")
        
        # Sort appointments by date
        sorted_appts = sorted(st.session_state.appointments, key=lambda x: (x['date'], x['time']))
        
        if sorted_appts:
            for i, appt in enumerate(sorted_appts):
                with st.expander(f"📅 {appt['title']} - {appt['date']} at {appt['time']}"):
                    st.write(f"**Location:** {appt['location']}")
                    st.write(f"**Date:** {appt['date']}")
                    st.write(f"**Time:** {appt['time']}")
                    
                    if st.button(f"Remove Appointment", key=f"remove_appt_{i}"):
                        st.session_state.appointments.pop(i)
                        st.rerun()
        else:
            st.info("No appointments scheduled")
    
    with col2:
        # Add new appointment
        st.subheader("Add New Appointment")
        
        with st.form("add_appointment"):
            title = st.text_input("Appointment Title", placeholder="e.g., Doctor Visit")
            date = st.date_input("Date", min_value=datetime.date.today())
            time = st.time_input("Time", value=datetime.time(10, 0))
            location = st.text_input("Location", placeholder="e.g., Main Street Clinic")
            
            if st.form_submit_button("Add Appointment", use_container_width=True):
                if title and location:
                    st.session_state.appointments.append({
                        'title': title,
                        'date': date,
                        'time': time.strftime("%H:%M"),
                        'location': location
                    })
                    st.success(f"Added {title} to appointments")
                    st.rerun()
                else:
                    st.error("Please fill in title and location")

def show_contacts(app):
    """Emergency contacts management"""
    st.markdown('<div class="section-header">📞 Emergency Contacts</div>', unsafe_allow_html=True)
    
    # Emergency call button
    if st.button("🚨 EMERGENCY CALL - CONTACT HELP NOW", 
                use_container_width=True, 
                type="primary",
                key="emergency_main"):
        show_emergency_call()
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Current contacts
        st.subheader("Your Contacts")
        
        for i, contact in enumerate(st.session_state.contacts):
            st.markdown(f"""
            <div class="contact-card">
                <h3>👤 {contact['name']}</h3>
                <p class="large-text"><strong>Phone:</strong> {contact['phone']}</p>
                <p class="large-text"><strong>Relationship:</strong> {contact['relationship']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button(f"Call {contact['name']}", key=f"call_{i}"):
                    st.info(f"📞 Calling {contact['name']} at {contact['phone']}")
            with col_b:
                if st.button(f"Remove", key=f"remove_contact_{i}"):
                    st.session_state.contacts.pop(i)
                    st.rerun()
    
    with col2:
        # Add new contact
        st.subheader("Add New Contact")
        
        with st.form("add_contact"):
            name = st.text_input("Name")
            phone = st.text_input("Phone Number")
            relationship = st.selectbox("Relationship", 
                                      ["Family", "Friend", "Doctor", "Caregiver", "Neighbor"])
            
            if st.form_submit_button("Add Contact", use_container_width=True):
                if name and phone:
                    st.session_state.contacts.append({
                        'name': name,
                        'phone': phone,
                        'relationship': relationship
                    })
                    st.success(f"Added {name} as emergency contact")
                    st.rerun()
                else:
                    st.error("Please fill in name and phone number")

def show_emergency_call():
    """Emergency call functionality"""
    st.markdown("---")
    st.markdown("""
    <div style='background-color: #FF6B6B; padding: 30px; border-radius: 15px; text-align: center;'>
        <h1 style='color: white; font-size: 3rem;'>🚨 EMERGENCY ASSISTANCE</h1>
        <p style='color: white; font-size: 1.5rem;'>Help is on the way! Your emergency contacts have been notified.</p>
        <p style='color: white; font-size: 1.2rem;'>Your location has been shared with your contacts.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Simulate calling process
    with st.spinner("Connecting to emergency services..."):
        time.sleep(2)
        st.success("✅ Emergency services notified")
        time.sleep(1)
        st.success("✅ Location shared with contacts")
        time.sleep(1)
        st.success("✅ Medical information transmitted")

def show_health_tracking(app):
    """Health vitals tracking"""
    st.markdown('<div class="section-header">❤️ Health Tracking</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Vitals history
        st.subheader("Health History")
        
        if st.session_state.vitals:
            # Convert to DataFrame for better display
            vitals_df = pd.DataFrame(st.session_state.vitals)
            st.dataframe(vitals_df, use_container_width=True)
            
            # Simple chart for blood pressure
            bp_readings = [v for v in st.session_state.vitals if v['type'] == 'blood_pressure']
            if bp_readings:
                dates = [v['timestamp'] for v in bp_readings]
                systolic = [v['systolic'] for v in bp_readings]
                diastolic = [v['diastolic'] for v in bp_readings]
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=dates, y=systolic, name='Systolic', line=dict(color='red')))
                fig.add_trace(go.Scatter(x=dates, y=diastolic, name='Diastolic', line=dict(color='blue')))
                fig.update_layout(title="Blood Pressure Trend", xaxis_title="Date", yaxis_title="mmHg")
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No health data recorded yet")
    
    with col2:
        # Log new vitals
        st.subheader("Log New Vitals")
        
        vital_type = st.selectbox("Select Measurement", 
                                 ["Blood Pressure", "Blood Sugar", "Weight", "Heart Rate"])
        
        with st.form("log_vitals"):
            if vital_type == "Blood Pressure":
                col_a, col_b = st.columns(2)
                with col_a:
                    systolic = st.number_input("Systolic", min_value=50, max_value=200, value=120)
                with col_b:
                    diastolic = st.number_input("Diastolic", min_value=30, max_value=150, value=80)
                
            elif vital_type == "Blood Sugar":
                sugar = st.number_input("Blood Sugar (mg/dL)", min_value=50, max_value=500, value=100)
                
            elif vital_type == "Weight":
                weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70)
                
            elif vital_type == "Heart Rate":
                heart_rate = st.number_input("Heart Rate (bpm)", min_value=30, max_value=200, value=72)
            
            notes = st.text_area("Notes (optional)")
            
            if st.form_submit_button("Save Measurement", use_container_width=True):
                timestamp = datetime.datetime.now().isoformat()
                
                if vital_type == "Blood Pressure":
                    st.session_state.vitals.append({
                        'type': 'blood_pressure',
                        'systolic': systolic,
                        'diastolic': diastolic,
                        'timestamp': timestamp,
                        'notes': notes
                    })
                elif vital_type == "Blood Sugar":
                    st.session_state.vitals.append({
                        'type': 'blood_sugar',
                        'value': sugar,
                        'timestamp': timestamp,
                        'notes': notes
                    })
                elif vital_type == "Weight":
                    st.session_state.vitals.append({
                        'type': 'weight',
                        'value': weight,
                        'timestamp': timestamp,
                        'notes': notes
                    })
                elif vital_type == "Heart Rate":
                    st.session_state.vitals.append({
                        'type': 'heart_rate',
                        'value': heart_rate,
                        'timestamp': timestamp,
                        'notes': notes
                    })
                
                st.success("Health data saved successfully!")
                st.rerun()

def show_photos(app):
    """Photo album"""
    st.markdown('<div class="section-header">🖼️ Family Photo Album</div>', unsafe_allow_html=True)
    
    st.info("In a full implementation, this would display uploaded family photos")
    
    # Sample photo gallery (in real app, these would be uploaded images)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.image("https://via.placeholder.com/300x200/4ECDC4/FFFFFF?text=Family+Photo+1", 
                caption="Family Gathering", use_column_width=True)
    
    with col2:
        st.image("https://via.placeholder.com/300x200/45B7D1/FFFFFF?text=Family+Photo+2", 
                caption="Birthday Celebration", use_column_width=True)
    
    with col3:
        st.image("https://via.placeholder.com/300x200/96CEB4/FFFFFF?text=Family+Photo+3", 
                caption="Holiday Party", use_column_width=True)
    
    # Upload new photos
    st.subheader("Add New Photos")
    uploaded_file = st.file_uploader("Choose a photo", type=['jpg', 'jpeg', 'png'])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Photo", use_column_width=True)
        st.success("Photo uploaded successfully!")

def show_games(app):
    """Games and activities"""
    st.markdown('<div class="section-header">🎮 Games & Activities</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Memory Game", "Puzzle", "Trivia"])
    
    with tab1:
        st.subheader("Memory Card Game")
        st.info("Match the pairs of cards!")
        
        # Simple memory game implementation
        if st.button("Start Memory Game", use_container_width=True):
            st.write("Game started! This would be a full memory matching game in a complete implementation.")
            
    with tab2:
        st.subheader("Daily Puzzle")
        st.write("Today's puzzle: What has keys but can't open locks?")
        
        answer = st.text_input("Your answer:")
        if st.button("Check Answer"):
            if answer.lower() == "piano":
                st.success("🎉 Correct! Well done!")
            else:
                st.error("Try again!")
    
    with tab3:
        st.subheader("Senior Trivia")
        st.write("Test your knowledge!")
        
        question = "What year did the first man walk on the moon?"
        options = ["1965", "1969", "1972", "1975"]
        
        selected = st.radio(question, options)
        if st.button("Submit Answer"):
            if selected == "1969":
                st.success("✅ Correct! Apollo 11 landed in 1969.")
            else:
                st.error("❌ Incorrect. The correct answer is 1969.")

def show_password_vault(app):
    """Password management"""
    st.markdown('<div class="section-header">🔒 Password Vault</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Saved Passwords")
        
        if st.session_state.passwords:
            for service, password in st.session_state.passwords.items():
                with st.expander(f"🔑 {service}"):
                    st.write(f"Password: {'*' * len(password)}")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button(f"Show", key=f"show_{service}"):
                            st.info(f"Password for {service}: {password}")
                    with col_b:
                        if st.button(f"Remove", key=f"remove_pw_{service}"):
                            del st.session_state.passwords[service]
                            st.rerun()
        else:
            st.info("No passwords saved yet")
    
    with col2:
        st.subheader("Add New Password")
        
        with st.form("add_password"):
            service = st.text_input("Service Name", placeholder="e.g., Email, Bank")
            password = st.text_input("Password", type="password")
            
            if st.form_submit_button("Save Password", use_container_width=True):
                if service and password:
                    st.session_state.passwords[service] = password
                    st.success(f"Password for {service} saved securely")
                    st.rerun()
                else:
                    st.error("Please fill in both fields")

def show_location_services(app):
    """Location services"""
    st.markdown('<div class="section-header">📍 Location Services</div>', unsafe_allow_html=True)
    
    # Simulated location
    st.subheader("Your Current Location")
    
    # Create a simple map
    fig = go.Figure(go.Scattermapbox(
        lat=[37.7749],
        lon=[-122.4194],
        mode='markers',
        marker=dict(size=20, color='red'),
        text=["Your Location"]
    ))
    
    fig.update_layout(
        mapbox=dict(
            style="open-street-map",
            zoom=12,
            center=dict(lat=37.7749, lon=-122.4194)
        ),
        height=400,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.write("**Address:** 123 Main Street, San Francisco, CA 94105")
    
    # Location actions
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📍 Share Location", use_container_width=True):
            st.success("Location shared with emergency contacts")
    
    with col2:
        if st.button("🚕 Get Directions Home", use_container_width=True):
            st.info("Directions to home: Continue straight for 2 miles, then turn left on Oak Street")
    
    with col3:
        if st.button("🏠 Set Home Location", use_container_width=True):
            st.success("Home location updated to current position")

if __name__ == "__main__":
    main()
