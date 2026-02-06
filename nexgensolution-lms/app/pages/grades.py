"""
Grades Page
View and manage student grades and assignments
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import init_session_state, require_auth, get_user_role
from utils.styles import get_custom_css
from components.ui_components import (
    render_page_header, render_sidebar_nav, render_grade_badge, render_progress_bar
)
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Grades - NexGenSolution LMS",
    page_icon="📊",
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
elif nav_action != "grades":
    st.switch_page(f"app/pages/{nav_action}.py")

# Page header
if user_role == "instructor":
    render_page_header("Grading Center", "Review and grade student submissions", "✅")
else:
    render_page_header("My Grades", "Track your academic performance", "📊")

# Instructor view - Grading interface
if user_role == "instructor":
    # Course selection
    courses = db.get_courses({"instructor_id": user_id})
    
    if courses:
        course_options = {c.get("title", "Untitled"): c.get("id") for c in courses}
        selected_course = st.selectbox("Select Course", list(course_options.keys()))
        selected_course_id = course_options[selected_course]
        
        # Tabs for different grading views
        tab1, tab2, tab3 = st.tabs(["📝 Pending Submissions", "✅ Graded", "📊 Grade Overview"])
        
        with tab1:
            st.markdown("### 📝 Pending Submissions")
            
            # Sample pending submissions
            pending_submissions = [
                {
                    "student": "Alice Johnson",
                    "assignment": "Final Project",
                    "submitted": "2 hours ago",
                    "status": "pending"
                },
                {
                    "student": "Bob Smith",
                    "assignment": "Midterm Essay",
                    "submitted": "5 hours ago",
                    "status": "pending"
                },
                {
                    "student": "Charlie Brown",
                    "assignment": "Assignment 3",
                    "submitted": "1 day ago",
                    "status": "pending"
                }
            ]
            
            for submission in pending_submissions:
                st.markdown(f"""
                    <div class="custom-card">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <div>
                                <div style="font-weight: 600; font-size: 16px; margin-bottom: 4px;">
                                    {submission['student']}
                                </div>
                                <div style="color: #6b7280; font-size: 14px;">
                                    {submission['assignment']} • Submitted {submission['submitted']}
                                </div>
                            </div>
                            <span class="badge badge-warning">Pending Review</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                col1, col2 = st.columns([4, 1])
                with col2:
                    if st.button("Grade Now", key=f"grade_{submission['student']}", type="primary", use_container_width=True):
                        st.session_state.grading_submission = submission
                        st.session_state.show_grading_modal = True
                
                st.markdown("<br>", unsafe_allow_html=True)
            
            # Grading modal
            if st.session_state.get("show_grading_modal", False):
                st.markdown("---")
                st.markdown("### ✏️ Grade Submission")
                
                submission = st.session_state.grading_submission
                
                st.info(f"**Student:** {submission['student']} | **Assignment:** {submission['assignment']}")
                
                with st.form("grading_form"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        grade = st.number_input("Grade (out of 100)", min_value=0, max_value=100, value=85)
                    
                    with col2:
                        letter_grade = st.text_input("Letter Grade", value="B", disabled=True)
                    
                    feedback = st.text_area(
                        "Feedback",
                        placeholder="Provide detailed feedback to the student...",
                        height=150
                    )
                    
                    col1, col2, col3 = st.columns([2, 1, 1])
                    with col2:
                        cancel_btn = st.form_submit_button("Cancel", use_container_width=True)
                    with col3:
                        submit_btn = st.form_submit_button("Submit Grade", type="primary", use_container_width=True)
                    
                    if cancel_btn:
                        st.session_state.show_grading_modal = False
                        st.rerun()
                    
                    if submit_btn:
                        st.success(f"✅ Grade submitted for {submission['student']}!")
                        st.session_state.show_grading_modal = False
                        st.balloons()
                        st.rerun()
        
        with tab2:
            st.markdown("### ✅ Graded Submissions")
            
            # Sample graded submissions
            graded_data = {
                "Student": ["David Lee", "Emma Wilson", "Frank Miller", "Grace Taylor"],
                "Assignment": ["Final Project", "Midterm Essay", "Assignment 3", "Quiz 2"],
                "Grade": [92, 88, 76, 95],
                "Submitted": ["2 days ago", "3 days ago", "5 days ago", "1 week ago"],
                "Graded": ["1 day ago", "2 days ago", "4 days ago", "5 days ago"]
            }
            
            df = pd.DataFrame(graded_data)
            
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )
        
        with tab3:
            st.markdown("### 📊 Grade Distribution")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Overall Statistics")
                
                st.metric("Average Grade", "85.3%")
                st.metric("Highest Grade", "98%")
                st.metric("Lowest Grade", "62%")
                st.metric("Submissions Pending", "8")
            
            with col2:
                st.markdown("#### Grade Distribution")
                
                import plotly.express as px
                
                grade_dist = pd.DataFrame({
                    'Grade': ['A (90-100)', 'B (80-89)', 'C (70-79)', 'D (60-69)', 'F (0-59)'],
                    'Count': [12, 15, 8, 3, 2]
                })
                
                fig = px.bar(
                    grade_dist,
                    x='Grade',
                    y='Count',
                    color='Count',
                    color_continuous_scale='Blues'
                )
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    height=300,
                    showlegend=False
                )
                st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("👨‍🏫 You don't have any courses yet. Create a course to start grading assignments.")

# Student view - View own grades
else:
    # Overview
    st.markdown("### 📊 Academic Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-label">Overall GPA</div>
                <div class="stat-number">3.7</div>
                <div style="font-size: 14px; margin-top: 8px;">B+ Average</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="stat-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                <div class="stat-label">Completed</div>
                <div class="stat-number">15</div>
                <div style="font-size: 14px; margin-top: 8px;">Assignments</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                <div class="stat-label">Pending</div>
                <div class="stat-number">3</div>
                <div style="font-size: 14px; margin-top: 8px;">Assignments</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class="stat-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                <div class="stat-label">Best Grade</div>
                <div class="stat-number">98%</div>
                <div style="font-size: 14px; margin-top: 8px;">Python Exam</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Course grades
    st.markdown("### 📚 Grades by Course")
    
    # Sample course grades
    course_grades = [
        {
            "course": "Web Development 101",
            "assignments": 8,
            "completed": 7,
            "average": 87,
            "grade": "B+"
        },
        {
            "course": "Data Structures",
            "assignments": 10,
            "completed": 9,
            "average": 92,
            "grade": "A-"
        },
        {
            "course": "Python Programming",
            "assignments": 6,
            "completed": 6,
            "average": 78,
            "grade": "C+"
        }
    ]
    
    for course in course_grades:
        st.markdown(f"""
            <div class="custom-card">
                <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 16px;">
                    <div>
                        <h3 style="margin: 0; margin-bottom: 8px;">{course['course']}</h3>
                        <div style="color: #6b7280; font-size: 14px;">
                            {course['completed']}/{course['assignments']} assignments completed
                        </div>
                    </div>
                    <div style="text-align: right;">
                        <div style="font-size: 32px; font-weight: 700; color: #667eea;">
                            {course['grade']}
                        </div>
                        <div style="color: #6b7280; font-size: 14px;">
                            {course['average']}% average
                        </div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Progress bar
        progress = (course['completed'] / course['assignments']) * 100
        render_progress_bar(progress, f"Completion: {progress:.0f}%")
        
        col1, col2 = st.columns([4, 1])
        with col2:
            st.button("View Details", key=f"view_{course['course']}", use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
    
    # Recent grades
    st.markdown("### 🕒 Recent Grades")
    
    recent_grades = {
        "Assignment": ["Final Project", "Midterm Exam", "Assignment 5", "Quiz 3", "Lab Report 2"],
        "Course": ["Web Dev", "Data Structures", "Python", "Data Structures", "Python"],
        "Grade": [92, 88, 85, 95, 78],
        "Feedback": ["Excellent work!", "Good understanding", "Well done", "Perfect!", "Needs improvement"]
    }
    
    df = pd.DataFrame(recent_grades)
    st.dataframe(df, use_container_width=True, hide_index=True)
