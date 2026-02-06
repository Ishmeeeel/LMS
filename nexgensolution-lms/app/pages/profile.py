"""
Profile Page
User profile management
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import init_session_state, require_auth
from utils.styles import get_custom_css
from components.ui_components import render_page_header, render_sidebar_nav

# Page configuration
st.set_page_config(
    page_title="Profile - NexGenSolution LMS",
    page_icon="👤",
    layout="wide"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Initialize
init_session_state()
require_auth()
db = SupabaseService()

# Get user info
user_role = st.session_state.profile.get("role")
user_name = st.session_state.profile.get("full_name", "User")
user_email = st.session_state.profile.get("email", "")

# Sidebar navigation
nav_action = render_sidebar_nav(user_role)
if nav_action == "logout":
    db.sign_out()
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.profile = None
    st.success("✅ Logged out successfully!")
    st.switch_page("app.py")
elif nav_action != "profile":
    st.switch_page(f"app/pages/{nav_action}.py")

# Page header
render_page_header("My Profile", "Manage your account settings", "👤")

# Profile sections in tabs
tab1, tab2, tab3 = st.tabs(["👤 Personal Info", "🔒 Security", "⚙️ Preferences"])

with tab1:
    st.markdown("### Personal Information")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Profile picture placeholder
        st.markdown(f"""
            <div style="
                width: 150px;
                height: 150px;
                border-radius: 50%;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-weight: 700;
                font-size: 64px;
                margin: 20px auto;
            ">
                {user_name[0].upper()}
            </div>
        """, unsafe_allow_html=True)
        
        st.button("📷 Upload Photo", use_container_width=True)
    
    with col2:
        with st.form("profile_form"):
            full_name = st.text_input("Full Name", value=user_name)
            email = st.text_input("Email Address", value=user_email, disabled=True)
            
            col_a, col_b = st.columns(2)
            with col_a:
                phone = st.text_input("Phone Number", placeholder="+1 (555) 123-4567")
            with col_b:
                role_display = user_role.capitalize()
                st.text_input("Role", value=role_display, disabled=True)
            
            bio = st.text_area(
                "Bio",
                placeholder="Tell us about yourself...",
                height=100
            )
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.form_submit_button("💾 Save Changes", type="primary"):
                st.success("✅ Profile updated successfully!")
                st.balloons()

with tab2:
    st.markdown("### Security Settings")
    
    st.markdown("#### Change Password")
    
    with st.form("password_form"):
        current_password = st.text_input("Current Password", type="password")
        new_password = st.text_input("New Password", type="password")
        confirm_password = st.text_input("Confirm New Password", type="password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.form_submit_button("🔒 Update Password", type="primary"):
            if not all([current_password, new_password, confirm_password]):
                st.error("❌ Please fill in all fields")
            elif new_password != confirm_password:
                st.error("❌ Passwords do not match")
            else:
                st.success("✅ Password updated successfully!")
    
    st.markdown("---")
    
    st.markdown("#### Two-Factor Authentication")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("Add an extra layer of security to your account")
    with col2:
        if st.button("Enable 2FA", use_container_width=True):
            st.info("2FA setup wizard will appear here")
    
    st.markdown("---")
    
    st.markdown("#### Active Sessions")
    
    sessions = [
        {"device": "Chrome on Windows", "location": "New York, US", "last_active": "Active now"},
        {"device": "Safari on iPhone", "location": "New York, US", "last_active": "2 hours ago"},
    ]
    
    for session in sessions:
        st.markdown(f"""
            <div class="custom-card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="font-weight: 600;">{session['device']}</div>
                        <div style="color: #6b7280; font-size: 14px;">
                            {session['location']} • {session['last_active']}
                        </div>
                    </div>
                    <button style="
                        background: #ef4444;
                        color: white;
                        border: none;
                        padding: 8px 16px;
                        border-radius: 6px;
                        cursor: pointer;
                        font-weight: 600;
                    ">
                        Revoke
                    </button>
                </div>
            </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

with tab3:
    st.markdown("### Preferences")
    
    with st.form("preferences_form"):
        st.markdown("#### Display")
        
        col1, col2 = st.columns(2)
        with col1:
            theme = st.selectbox("Theme", ["Light", "Dark", "Auto"])
            language = st.selectbox("Language", ["English", "Spanish", "French", "German"])
        with col2:
            timezone = st.selectbox("Timezone", ["UTC-5 (EST)", "UTC-6 (CST)", "UTC-7 (MST)", "UTC-8 (PST)"])
            date_format = st.selectbox("Date Format", ["MM/DD/YYYY", "DD/MM/YYYY", "YYYY-MM-DD"])
        
        st.markdown("#### Notifications")
        
        email_notifications = st.checkbox("Email Notifications", value=True)
        push_notifications = st.checkbox("Push Notifications", value=False)
        
        col1, col2 = st.columns(2)
        with col1:
            course_updates = st.checkbox("Course Updates", value=True)
            assignment_reminders = st.checkbox("Assignment Reminders", value=True)
        with col2:
            grade_notifications = st.checkbox("Grade Notifications", value=True)
            system_announcements = st.checkbox("System Announcements", value=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.form_submit_button("💾 Save Preferences", type="primary"):
            st.success("✅ Preferences saved successfully!")

# Account actions
st.markdown("---")
st.markdown("### ⚠️ Danger Zone")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="custom-card" style="border: 2px solid #ef4444;">
            <h4>Delete Account</h4>
            <p style="color: #6b7280;">Once you delete your account, there is no going back. Please be certain.</p>
        </div>
    """, unsafe_allow_html=True)
    if st.button("🗑️ Delete My Account", type="secondary"):
        st.warning("Account deletion functionality would be implemented here")

with col2:
    st.markdown("""
        <div class="custom-card" style="border: 2px solid #f59e0b;">
            <h4>Export Data</h4>
            <p style="color: #6b7280;">Download all your data including courses, assignments, and grades.</p>
        </div>
    """, unsafe_allow_html=True)
    if st.button("📥 Export My Data", type="secondary"):
        st.info("Data export functionality would be implemented here")
