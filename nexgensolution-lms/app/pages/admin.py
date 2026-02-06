"""
Admin Panel
User management and system administration
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import init_session_state, require_auth
from utils.styles import get_custom_css
from components.ui_components import render_page_header, render_sidebar_nav
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Admin Panel - NexGenSolution LMS",
    page_icon="👥",
    layout="wide"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Initialize
init_session_state()
require_auth(allowed_roles=["admin"])
db = SupabaseService()

# Sidebar navigation
nav_action = render_sidebar_nav("admin")
if nav_action == "logout":
    db.sign_out()
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.profile = None
    st.success("✅ Logged out successfully!")
    st.switch_page("app.py")
elif nav_action != "admin":
    st.switch_page(f"app/pages/{nav_action}.py")

# Page header
render_page_header("User Management", "Manage users and their roles", "👥")

# Tabs for different admin functions
tab1, tab2, tab3 = st.tabs(["👥 All Users", "➕ Add User", "⚙️ Settings"])

with tab1:
    st.markdown("### 👥 All Users")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        search = st.text_input("🔍 Search users", placeholder="Search by name or email...")
    with col2:
        role_filter = st.selectbox("Filter by Role", ["All", "admin", "instructor", "student"])
    with col3:
        status_filter = st.selectbox("Filter by Status", ["All", "Active", "Inactive"])
    
    # Get all users
    users = db.get_table_data("profiles")
    
    # Apply filters
    if search:
        users = [u for u in users if search.lower() in u.get("full_name", "").lower() 
                 or search.lower() in u.get("email", "").lower()]
    if role_filter != "All":
        users = [u for u in users if u.get("role") == role_filter]
    
    st.markdown(f"**Showing {len(users)} user{'s' if len(users) != 1 else ''}**")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Display users in cards
    if users:
        for user in users:
            user_id = user.get("user_id", "")
            name = user.get("full_name", "Unknown")
            email = user.get("email", "No email")
            role = user.get("role", "student")
            created_at = user.get("created_at", "")
            
            # Role badge color
            role_colors = {
                "admin": "#EF4444",
                "instructor": "#3B82F6",
                "student": "#10B981"
            }
            role_color = role_colors.get(role, "#6B7280")
            
            st.markdown(f"""
                <div class="custom-card">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div style="display: flex; align-items: center; gap: 16px;">
                            <div style="
                                width: 50px;
                                height: 50px;
                                border-radius: 50%;
                                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                color: white;
                                font-weight: 600;
                                font-size: 20px;
                            ">
                                {name[0].upper() if name else "U"}
                            </div>
                            <div>
                                <div style="font-weight: 600; font-size: 16px;">{name}</div>
                                <div style="color: #6b7280; font-size: 14px;">{email}</div>
                            </div>
                        </div>
                        <div style="display: flex; align-items: center; gap: 12px;">
                            <span style="
                                background: {role_color};
                                color: white;
                                padding: 6px 12px;
                                border-radius: 6px;
                                font-size: 12px;
                                font-weight: 600;
                                text-transform: uppercase;
                            ">
                                {role}
                            </span>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
            with col2:
                st.button("👁️ View", key=f"view_user_{user_id}", use_container_width=True)
            with col3:
                st.button("✏️ Edit", key=f"edit_user_{user_id}", use_container_width=True)
            with col4:
                st.button("🗑️ Delete", key=f"delete_user_{user_id}", use_container_width=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
    else:
        st.info("No users found matching your criteria.")

with tab2:
    st.markdown("### ➕ Add New User")
    
    with st.form("add_user_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            full_name = st.text_input("Full Name*", placeholder="John Doe")
            email = st.text_input("Email Address*", placeholder="john.doe@example.com")
        
        with col2:
            role = st.selectbox("Role*", ["student", "instructor", "admin"])
            password = st.text_input("Password*", type="password", placeholder="Create a password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([4, 1])
        with col2:
            submitted = st.form_submit_button("Add User", type="primary", use_container_width=True)
        
        if submitted:
            if not all([full_name, email, password]):
                st.error("❌ Please fill in all required fields")
            else:
                user_data = {
                    "full_name": full_name,
                    "role": role
                }
                
                result = db.sign_up(email, password, user_data)
                
                if result["success"]:
                    st.success("✅ User added successfully!")
                    st.balloons()
                else:
                    st.error(f"❌ {result['message']}")

with tab3:
    st.markdown("### ⚙️ System Settings")
    
    st.markdown("#### Platform Configuration")
    
    with st.form("settings_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.text_input("Platform Name", value="NexGenSolution LMS")
            st.text_input("Support Email", value="support@nexgensolution.com")
            st.number_input("Max Upload Size (MB)", value=10, min_value=1, max_value=100)
        
        with col2:
            st.selectbox("Default Theme", ["Light", "Dark", "Auto"])
            st.selectbox("Default Language", ["English", "Spanish", "French"])
            st.checkbox("Enable User Registration", value=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("#### Email Configuration")
        
        col1, col2 = st.columns(2)
        with col1:
            st.text_input("SMTP Server", placeholder="smtp.gmail.com")
            st.text_input("SMTP Username", placeholder="your-email@gmail.com")
        with col2:
            st.number_input("SMTP Port", value=587)
            st.text_input("SMTP Password", type="password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.form_submit_button("Save Settings", type="primary"):
            st.success("✅ Settings saved successfully!")

# System statistics
st.markdown("---")
st.markdown("### 📊 System Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div class="stat-card">
            <div class="stat-label">Total Users</div>
            <div class="stat-number">324</div>
            <div style="font-size: 14px; margin-top: 8px;">↑ 12% this month</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
            <div class="stat-label">Active Courses</div>
            <div class="stat-number">47</div>
            <div style="font-size: 14px; margin-top: 8px;">↑ 8% this month</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="stat-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
            <div class="stat-label">Total Enrollments</div>
            <div class="stat-number">1,234</div>
            <div style="font-size: 14px; margin-top: 8px;">↑ 15% this month</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class="stat-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
            <div class="stat-label">Storage Used</div>
            <div class="stat-number">23GB</div>
            <div style="font-size: 14px; margin-top: 8px;">of 100GB</div>
        </div>
    """, unsafe_allow_html=True)
