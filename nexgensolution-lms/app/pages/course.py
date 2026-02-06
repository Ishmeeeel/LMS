"""
Course Management Page
Create, view, edit, and manage courses
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import init_session_state, require_auth, get_user_role
from utils.styles import get_custom_css
from components.ui_components import (
    render_page_header, render_sidebar_nav, render_course_card, render_empty_state
)

# Page configuration
st.set_page_config(
    page_title="Courses - NexGenSolution LMS",
    page_icon="📚",
    layout="wide"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Initialize
init_session_state()
require_auth()
db = SupabaseService()

# Get user info
user_role = get_user_role()
user_id = st.session_state.user.id

# Sidebar navigation
nav_action = render_sidebar_nav(user_role)
if nav_action == "logout":
    db.sign_out()
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.profile = None
    st.success("✅ Logged out successfully!")
    st.switch_page("app.py")
elif nav_action != "course":
    st.switch_page(f"app/pages/{nav_action}.py")

# Page header
if user_role == "admin":
    render_page_header("All Courses", "Manage all courses in the platform", "📚")
elif user_role == "instructor":
    render_page_header("My Courses", "Create and manage your courses", "📚")
else:
    render_page_header("My Courses", "View your enrolled courses", "📚")

# Create course modal (for admin and instructor)
if user_role in ["admin", "instructor"]:
    if st.button("➕ Create New Course", type="primary"):
        st.session_state.show_create_modal = True
    
    if st.session_state.get("show_create_modal", False):
        st.markdown("---")
        st.markdown("### ➕ Create New Course")
        
        with st.form("create_course_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                title = st.text_input("Course Title*", placeholder="Introduction to Python")
                category = st.selectbox(
                    "Category*",
                    ["Technology", "Business", "Arts", "Science", "Mathematics", "Language"]
                )
                duration = st.number_input("Duration (weeks)*", min_value=1, max_value=52, value=8)
            
            with col2:
                instructor_name = st.text_input("Instructor Name*", 
                    value=st.session_state.profile.get("full_name", "")
                )
                level = st.selectbox("Level*", ["Beginner", "Intermediate", "Advanced"])
                max_students = st.number_input("Max Students*", min_value=1, max_value=500, value=50)
            
            description = st.text_area(
                "Course Description*",
                placeholder="Provide a detailed description of the course...",
                height=150
            )
            
            learning_objectives = st.text_area(
                "Learning Objectives",
                placeholder="- Objective 1\n- Objective 2\n- Objective 3",
                height=100
            )
            
            prerequisites = st.text_input("Prerequisites", placeholder="Basic programming knowledge")
            
            col1, col2, col3 = st.columns([2, 1, 1])
            with col2:
                cancel_btn = st.form_submit_button("Cancel", use_container_width=True)
            with col3:
                submit_btn = st.form_submit_button("Create Course", type="primary", use_container_width=True)
            
            if cancel_btn:
                st.session_state.show_create_modal = False
                st.rerun()
            
            if submit_btn:
                if not all([title, category, instructor_name, description]):
                    st.error("❌ Please fill in all required fields")
                else:
                    course_data = {
                        "title": title,
                        "description": description,
                        "category": category,
                        "instructor_id": user_id,
                        "instructor_name": instructor_name,
                        "level": level,
                        "duration_weeks": duration,
                        "max_students": max_students,
                        "learning_objectives": learning_objectives,
                        "prerequisites": prerequisites,
                        "status": "active",
                        "created_at": "now()"
                    }
                    
                    result = db.create_course(course_data)
                    
                    if result["success"]:
                        st.success("✅ Course created successfully!")
                        st.session_state.show_create_modal = False
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {result['message']}")

# Display courses
st.markdown("---")

# Filter options
col1, col2, col3, col4 = st.columns(4)
with col1:
    search_query = st.text_input("🔍 Search", placeholder="Search courses...")
with col2:
    category_filter = st.selectbox(
        "Category",
        ["All", "Technology", "Business", "Arts", "Science", "Mathematics", "Language"]
    )
with col3:
    level_filter = st.selectbox("Level", ["All", "Beginner", "Intermediate", "Advanced"])
with col4:
    status_filter = st.selectbox("Status", ["All", "Active", "Draft", "Archived"])

# Get courses based on role
if user_role == "admin":
    courses = db.get_courses()
elif user_role == "instructor":
    courses = db.get_courses({"instructor_id": user_id})
else:
    enrollments = db.get_student_courses(user_id)
    courses = [e.get("courses", {}) for e in enrollments]

# Apply filters
if search_query:
    courses = [c for c in courses if search_query.lower() in c.get("title", "").lower()]
if category_filter != "All":
    courses = [c for c in courses if c.get("category") == category_filter]
if level_filter != "All":
    courses = [c for c in courses if c.get("level") == level_filter]
if status_filter != "All":
    courses = [c for c in courses if c.get("status", "").lower() == status_filter.lower()]

st.markdown(f"### 📚 Showing {len(courses)} course{'s' if len(courses) != 1 else ''}")

if courses:
    # Display courses in grid
    cols = st.columns(2)
    for idx, course in enumerate(courses):
        with cols[idx % 2]:
            # Course card with details
            course_id = course.get("id", "")
            title = course.get("title", "Untitled Course")
            description = course.get("description", "No description")
            instructor = course.get("instructor_name", "Unknown")
            category = course.get("category", "General")
            level = course.get("level", "Beginner")
            duration = course.get("duration_weeks", 0)
            
            st.markdown(f"""
                <div class="course-card">
                    <div class="course-header">
                        <h3 class="course-title">{title}</h3>
                        <span class="badge badge-info">{category}</span>
                    </div>
                    <div class="course-body">
                        <p style="color: #6b7280; margin-bottom: 16px; min-height: 60px;">
                            {description[:150]}{"..." if len(description) > 150 else ""}
                        </p>
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 12px;">
                            <div style="color: #6b7280; font-size: 14px;">
                                👨‍🏫 {instructor}
                            </div>
                            <div style="color: #6b7280; font-size: 14px;">
                                📊 {level}
                            </div>
                            <div style="color: #6b7280; font-size: 14px;">
                                ⏱️ {duration} weeks
                            </div>
                            <div style="color: #6b7280; font-size: 14px;">
                                ⭐ 4.8 rating
                            </div>
                        </div>
                    </div>
                    <div class="course-footer">
                        <div style="display: flex; gap: 8px;">
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Action buttons based on role
            if user_role in ["admin", "instructor"]:
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.button("👁️ View", key=f"view_{course_id}_{idx}", use_container_width=True)
                with col_b:
                    st.button("✏️ Edit", key=f"edit_{course_id}_{idx}", use_container_width=True)
                with col_c:
                    st.button("🗑️ Delete", key=f"delete_{course_id}_{idx}", use_container_width=True)
            else:
                col_a, col_b = st.columns(2)
                with col_a:
                    st.button("📖 Continue", key=f"continue_{course_id}_{idx}", type="primary", use_container_width=True)
                with col_b:
                    st.button("📊 View Progress", key=f"progress_{course_id}_{idx}", use_container_width=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
else:
    if user_role in ["admin", "instructor"]:
        render_empty_state(
            "📚",
            "No Courses Yet",
            "Create your first course to get started",
            "➕ Create Course"
        )
    else:
        render_empty_state(
            "📚",
            "No Enrolled Courses",
            "Browse available courses and start learning",
            "🔍 Browse Courses"
        )

# Course statistics (for admin and instructor)
if user_role in ["admin", "instructor"] and courses:
    st.markdown("---")
    st.markdown("### 📊 Course Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Courses", len(courses))
    
    with col2:
        total_students = sum([c.get("enrolled_count", 0) for c in courses])
        st.metric("Total Enrollments", total_students)
    
    with col3:
        avg_rating = 4.7
        st.metric("Average Rating", f"{avg_rating} ⭐")
    
    with col4:
        completion_rate = 78
        st.metric("Completion Rate", f"{completion_rate}%")
