"""
Dashboard Page
Main dashboard for all user roles with personalized content
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import init_session_state, require_auth, get_user_role
from utils.styles import get_custom_css
from components.ui_components import (
    render_stat_card, render_page_header, render_sidebar_nav,
    render_course_card, render_empty_state
)
import plotly.graph_objects as go
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Dashboard - NexGenSolution LMS",
    page_icon="🏠",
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
user_name = st.session_state.profile.get("full_name", "User")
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
elif nav_action != "dashboard":
    st.switch_page(f"app/pages/{nav_action}.py")

# Page header
render_page_header(
    f"Welcome back, {user_name}! 👋",
    "Here's what's happening with your learning today",
    "🏠"
)

# Get dashboard statistics
stats = db.get_dashboard_stats(user_id, user_role)

# Display role-specific dashboard
if user_role == "admin":
    # Admin Dashboard
    st.markdown("### 📊 Platform Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        render_stat_card(
            "Total Users",
            str(stats.get("total_users", 0)),
            "👥",
            "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
        )
    
    with col2:
        render_stat_card(
            "Total Courses",
            str(stats.get("total_courses", 0)),
            "📚",
            "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"
        )
    
    with col3:
        render_stat_card(
            "Total Enrollments",
            str(stats.get("total_enrollments", 0)),
            "📈",
            "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"
        )
    
    with col4:
        render_stat_card(
            "Active Sessions",
            "24",
            "⚡",
            "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 User Growth")
        
        # Sample data for user growth
        import pandas as pd
        growth_data = pd.DataFrame({
            'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
            'Users': [50, 75, 120, 180, 250, 320]
        })
        
        fig = px.line(
            growth_data, 
            x='Month', 
            y='Users',
            markers=True
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            height=300
        )
        fig.update_traces(
            line_color='#667eea',
            line_width=3
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Course Distribution")
        
        # Sample data for course distribution
        course_data = pd.DataFrame({
            'Category': ['Technology', 'Business', 'Arts', 'Science'],
            'Count': [25, 15, 10, 12]
        })
        
        fig = px.pie(
            course_data,
            values='Count',
            names='Category',
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Recent activity
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🕒 Recent Activity")
    
    activities = [
        {"icon": "👤", "action": "New user registration", "user": "Jane Smith", "time": "5 minutes ago"},
        {"icon": "📚", "action": "New course created", "user": "Prof. Johnson", "time": "15 minutes ago"},
        {"icon": "✅", "action": "Assignment submitted", "user": "Mike Wilson", "time": "1 hour ago"},
        {"icon": "⭐", "action": "Course completed", "user": "Sarah Davis", "time": "2 hours ago"},
    ]
    
    for activity in activities:
        st.markdown(f"""
            <div class="custom-card" style="padding: 16px; margin-bottom: 12px;">
                <div style="display: flex; align-items: center; gap: 16px;">
                    <div style="font-size: 24px;">{activity['icon']}</div>
                    <div style="flex: 1;">
                        <div style="font-weight: 600;">{activity['action']}</div>
                        <div style="color: #6b7280; font-size: 14px;">{activity['user']} • {activity['time']}</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

elif user_role == "instructor":
    # Instructor Dashboard
    st.markdown("### 📊 Teaching Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        render_stat_card(
            "My Courses",
            str(stats.get("my_courses", 0)),
            "📚",
            "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
        )
    
    with col2:
        render_stat_card(
            "Total Students",
            str(stats.get("total_students", 0)),
            "👥",
            "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"
        )
    
    with col3:
        render_stat_card(
            "Pending Reviews",
            "8",
            "📝",
            "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"
        )
    
    with col4:
        render_stat_card(
            "Avg. Rating",
            "4.8 ⭐",
            "🏆",
            "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # My courses
    st.markdown("### 📚 My Courses")
    courses = db.get_courses({"instructor_id": user_id})
    
    if courses:
        cols = st.columns(2)
        for idx, course in enumerate(courses[:4]):
            with cols[idx % 2]:
                render_course_card(course, show_actions=True)
    else:
        render_empty_state(
            "📚",
            "No Courses Yet",
            "Start by creating your first course!",
            "➕ Create Course"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Upcoming assignments
    st.markdown("### 📅 Upcoming Deadlines")
    st.markdown("""
        <div class="custom-card">
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #e5e7eb;">
                <div>
                    <div style="font-weight: 600;">Final Project Grading</div>
                    <div style="color: #6b7280; font-size: 14px;">Web Development 101</div>
                </div>
                <div style="color: #ef4444; font-weight: 600;">Due in 2 days</div>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #e5e7eb;">
                <div>
                    <div style="font-weight: 600;">Midterm Exam Review</div>
                    <div style="color: #6b7280; font-size: 14px;">Data Structures</div>
                </div>
                <div style="color: #f59e0b; font-weight: 600;">Due in 5 days</div>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0;">
                <div>
                    <div style="font-weight: 600;">Assignment 3 Grading</div>
                    <div style="color: #6b7280; font-size: 14px;">Python Programming</div>
                </div>
                <div style="color: #10b981; font-weight: 600;">Due in 7 days</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

else:  # student
    # Student Dashboard
    st.markdown("### 📊 Learning Progress")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        render_stat_card(
            "Enrolled Courses",
            str(stats.get("enrolled_courses", 0)),
            "📚",
            "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
        )
    
    with col2:
        render_stat_card(
            "Completed",
            "3",
            "✅",
            "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)"
        )
    
    with col3:
        render_stat_card(
            "Assignments",
            str(stats.get("submitted_assignments", 0)),
            "📝",
            "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"
        )
    
    with col4:
        render_stat_card(
            "Avg. Grade",
            "85%",
            "🎯",
            "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # My courses
    st.markdown("### 📚 My Courses")
    enrollments = db.get_student_courses(user_id)
    
    if enrollments:
        cols = st.columns(2)
        for idx, enrollment in enumerate(enrollments[:4]):
            course = enrollment.get("courses", {})
            with cols[idx % 2]:
                st.markdown(f"""
                    <div class="course-card">
                        <div class="course-header">
                            <h3 class="course-title">{course.get('title', 'Course Title')}</h3>
                        </div>
                        <div class="course-body">
                            <p style="color: #6b7280; margin-bottom: 16px;">
                                {course.get('description', 'No description')[:100]}...
                            </p>
                            <div style="margin-bottom: 12px;">
                                <div style="color: #6b7280; font-size: 14px; margin-bottom: 8px;">Progress: 65%</div>
                                <div style="height: 8px; background: #e5e7eb; border-radius: 4px; overflow: hidden;">
                                    <div style="width: 65%; height: 100%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);"></div>
                                </div>
                            </div>
                        </div>
                        <div class="course-footer">
                            <button style="background: none; border: none; color: #667eea; font-weight: 600; cursor: pointer;">
                                Continue Learning →
                            </button>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
    else:
        render_empty_state(
            "📚",
            "No Courses Enrolled",
            "Browse available courses and start learning!",
            "🔍 Browse Courses"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Upcoming assignments
    st.markdown("### 📅 Upcoming Assignments")
    st.markdown("""
        <div class="custom-card">
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #e5e7eb;">
                <div>
                    <div style="font-weight: 600;">Final Project Submission</div>
                    <div style="color: #6b7280; font-size: 14px;">Web Development 101</div>
                </div>
                <div style="color: #ef4444; font-weight: 600;">Due tomorrow</div>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #e5e7eb;">
                <div>
                    <div style="font-weight: 600;">Midterm Exam Prep</div>
                    <div style="color: #6b7280; font-size: 14px;">Data Structures</div>
                </div>
                <div style="color: #f59e0b; font-weight: 600;">Due in 3 days</div>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0;">
                <div>
                    <div style="font-weight: 600;">Assignment 3</div>
                    <div style="color: #6b7280; font-size: 14px;">Python Programming</div>
                </div>
                <div style="color: #10b981; font-weight: 600;">Due in 5 days</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
