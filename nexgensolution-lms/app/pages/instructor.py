"""
Instructor Page
For admin to manage instructors
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import init_session_state, require_auth
from utils.styles import get_custom_css
from components.ui_components import render_page_header, render_sidebar_nav

# Page configuration
st.set_page_config(
    page_title="Instructors - NexGenSolution LMS",
    page_icon="👨‍🏫",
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
elif nav_action != "instructor":
    st.switch_page(f"app/pages/{nav_action}.py")

# Page header
render_page_header("Instructor Management", "Manage instructor profiles and performance", "👨‍🏫")

# Get all instructors
instructors = db.get_table_data("profiles", {"role": "instructor"})

# Statistics
st.markdown("### 📊 Instructor Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Instructors", len(instructors))

with col2:
    st.metric("Active Instructors", len(instructors))

with col3:
    st.metric("Avg. Rating", "4.7 ⭐")

with col4:
    st.metric("Total Courses", "47")

st.markdown("---")

# Instructor list
st.markdown("### 👨‍🏫 All Instructors")

# Search and filter
col1, col2 = st.columns([3, 1])
with col1:
    search = st.text_input("🔍 Search instructors", placeholder="Search by name...")
with col2:
    sort_by = st.selectbox("Sort by", ["Name", "Rating", "Courses", "Students"])

# Display instructors
if instructors:
    for instructor in instructors:
        name = instructor.get("full_name", "Unknown")
        email = instructor.get("email", "No email")
        
        st.markdown(f"""
            <div class="custom-card">
                <div style="display: flex; align-items: center; gap: 20px;">
                    <div style="
                        width: 60px;
                        height: 60px;
                        border-radius: 50%;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        color: white;
                        font-weight: 700;
                        font-size: 24px;
                    ">
                        {name[0].upper()}
                    </div>
                    <div style="flex: 1;">
                        <h3 style="margin: 0; margin-bottom: 4px;">{name}</h3>
                        <div style="color: #6b7280; font-size: 14px; margin-bottom: 8px;">{email}</div>
                        <div style="display: flex; gap: 20px; font-size: 14px; color: #6b7280;">
                            <div>📚 5 courses</div>
                            <div>👥 120 students</div>
                            <div>⭐ 4.8 rating</div>
                        </div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([2, 1, 1])
        with col2:
            st.button("👁️ View Profile", key=f"view_inst_{email}", use_container_width=True)
        with col3:
            st.button("📊 Performance", key=f"perf_inst_{email}", use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
else:
    st.info("No instructors found.")
