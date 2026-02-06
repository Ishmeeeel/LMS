"""
Reusable UI Components
Professional, reusable components for the LMS platform
"""
import streamlit as st
from typing import Optional, List, Dict, Any
from utils.helpers import get_initials, generate_color_from_string, format_date, calculate_grade_letter


def render_stat_card(title: str, value: str, icon: str = "📊", gradient: str = "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"):
    """Render a statistics card"""
    st.markdown(f"""
        <div class="stat-card" style="background: {gradient};">
            <div style="font-size: 40px; margin-bottom: 8px;">{icon}</div>
            <div class="stat-number">{value}</div>
            <div class="stat-label">{title}</div>
        </div>
    """, unsafe_allow_html=True)


def render_course_card(course: Dict[str, Any], show_actions: bool = True):
    """Render a course card"""
    course_id = course.get("id", "")
    title = course.get("title", "Untitled Course")
    description = course.get("description", "No description available")
    instructor = course.get("instructor_name", "Unknown")
    students = course.get("enrolled_count", 0)
    
    st.markdown(f"""
        <div class="course-card">
            <div class="course-header">
                <h3 class="course-title">{title}</h3>
            </div>
            <div class="course-body">
                <p style="color: #6b7280; margin-bottom: 16px;">{description[:150]}...</p>
                <div style="display: flex; gap: 20px; color: #6b7280; font-size: 14px;">
                    <div>👨‍🏫 {instructor}</div>
                    <div>👥 {students} students</div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    if show_actions:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📖 View Details", key=f"view_{course_id}"):
                return {"action": "view", "course_id": course_id}
        with col2:
            if st.button("✏️ Edit", key=f"edit_{course_id}"):
                return {"action": "edit", "course_id": course_id}
    
    return None


def render_assignment_card(assignment: Dict[str, Any], show_actions: bool = True):
    """Render an assignment card"""
    assignment_id = assignment.get("id", "")
    title = assignment.get("title", "Untitled Assignment")
    description = assignment.get("description", "No description")
    due_date = assignment.get("due_date", "")
    points = assignment.get("total_points", 0)
    
    # Calculate if overdue
    from datetime import datetime
    is_overdue = False
    if due_date:
        try:
            due = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            is_overdue = due < datetime.now(due.tzinfo)
        except:
            pass
    
    status_badge = "🔴 Overdue" if is_overdue else "🟢 Active"
    
    st.markdown(f"""
        <div class="custom-card">
            <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 12px;">
                <h3 style="margin: 0;">{title}</h3>
                <span class="badge {'badge-danger' if is_overdue else 'badge-success'}">{status_badge}</span>
            </div>
            <p style="color: #6b7280; margin-bottom: 12px;">{description[:100]}...</p>
            <div style="display: flex; gap: 20px; color: #6b7280; font-size: 14px;">
                <div>📅 Due: {format_date(due_date) if due_date else 'No deadline'}</div>
                <div>🎯 {points} points</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    if show_actions:
        if st.button("📝 Submit Assignment", key=f"submit_{assignment_id}"):
            return {"action": "submit", "assignment_id": assignment_id}
    
    return None


def render_user_avatar(name: str, size: int = 40, show_name: bool = True):
    """Render a user avatar with initials"""
    initials = get_initials(name)
    color = generate_color_from_string(name)
    
    avatar_html = f"""
        <div style="display: flex; align-items: center; gap: 12px;">
            <div style="
                width: {size}px;
                height: {size}px;
                border-radius: 50%;
                background: {color};
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-weight: 600;
                font-size: {size // 2.5}px;
            ">
                {initials}
            </div>
            {f'<span style="font-weight: 500;">{name}</span>' if show_name else ''}
        </div>
    """
    st.markdown(avatar_html, unsafe_allow_html=True)


def render_grade_badge(grade: float, total: float = 100):
    """Render a grade badge with color"""
    percentage = (grade / total) * 100
    letter = calculate_grade_letter(percentage)
    
    color_map = {
        "A": "#10B981",
        "B": "#3B82F6",
        "C": "#F59E0B",
        "D": "#EF4444",
        "F": "#DC2626"
    }
    
    color = color_map.get(letter, "#6B7280")
    
    st.markdown(f"""
        <div style="display: inline-block;">
            <div style="
                background: {color};
                color: white;
                padding: 8px 16px;
                border-radius: 8px;
                font-weight: 600;
                font-size: 18px;
                text-align: center;
            ">
                {letter} ({percentage:.1f}%)
            </div>
        </div>
    """, unsafe_allow_html=True)


def render_progress_bar(percentage: float, label: str = "", height: int = 8):
    """Render a progress bar"""
    st.markdown(f"""
        <div>
            {f'<div style="margin-bottom: 8px; color: #6b7280; font-size: 14px;">{label}</div>' if label else ''}
            <div style="
                height: {height}px;
                background: #e5e7eb;
                border-radius: {height // 2}px;
                overflow: hidden;
            ">
                <div style="
                    width: {percentage}%;
                    height: 100%;
                    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
                    transition: width 0.3s ease;
                "></div>
            </div>
        </div>
    """, unsafe_allow_html=True)


def render_alert(message: str, alert_type: str = "info"):
    """Render a custom alert box"""
    icon_map = {
        "success": "✅",
        "error": "❌",
        "warning": "⚠️",
        "info": "ℹ️"
    }
    
    icon = icon_map.get(alert_type, "ℹ️")
    
    st.markdown(f"""
        <div class="alert alert-{alert_type}">
            <strong>{icon} {message}</strong>
        </div>
    """, unsafe_allow_html=True)


def render_empty_state(icon: str, title: str, description: str, action_label: Optional[str] = None):
    """Render an empty state"""
    st.markdown(f"""
        <div style="
            text-align: center;
            padding: 60px 20px;
            background: white;
            border-radius: 16px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        ">
            <div style="font-size: 64px; margin-bottom: 16px;">{icon}</div>
            <h3 style="color: #1f2937; margin-bottom: 8px;">{title}</h3>
            <p style="color: #6b7280;">{description}</p>
        </div>
    """, unsafe_allow_html=True)
    
    if action_label:
        st.button(action_label, type="primary")


def render_data_table(data: List[Dict[str, Any]], columns: List[str], actions: Optional[List[str]] = None):
    """Render a custom data table"""
    if not data:
        render_empty_state("📭", "No Data", "There are no items to display.")
        return
    
    import pandas as pd
    df = pd.DataFrame(data)
    
    if columns:
        df = df[columns]
    
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


def render_sidebar_nav(user_role: str):
    """Render sidebar navigation based on user role"""
    st.sidebar.title("🎓 NexGenSolution LMS")
    st.sidebar.markdown("---")
    
    # Common pages for all users
    pages = {
        "🏠 Dashboard": "dashboard",
        "👤 Profile": "profile"
    }
    
    # Role-specific pages
    if user_role == "admin":
        pages.update({
            "👥 Users": "admin",
            "📚 All Courses": "course",
            "👨‍🏫 Instructors": "instructor",
            "📊 Analytics": "analytics"
        })
    elif user_role == "instructor":
        pages.update({
            "📚 My Courses": "course",
            "📝 Assignments": "assignments",
            "✅ Grading": "grades"
        })
    elif user_role == "student":
        pages.update({
            "📚 My Courses": "course",
            "📝 Assignments": "assignments",
            "📊 Grades": "grades"
        })
    
    # Render navigation
    selected_page = st.sidebar.radio(
        "Navigation",
        list(pages.keys()),
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    
    # Logout button
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        return "logout"
    
    return pages[selected_page]


def render_page_header(title: str, subtitle: Optional[str] = None, icon: str = ""):
    """Render a page header"""
    st.markdown(f"""
        <div style="margin-bottom: 32px;">
            <h1 style="
                color: #1f2937;
                font-size: 36px;
                font-weight: 700;
                margin-bottom: 8px;
            ">
                {icon} {title}
            </h1>
            {f'<p style="color: #6b7280; font-size: 16px;">{subtitle}</p>' if subtitle else ''}
        </div>
    """, unsafe_allow_html=True)


def render_modal(title: str, content: str, show: bool = False):
    """Render a modal dialog"""
    if show:
        st.markdown(f"""
            <div style="
                position: fixed;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: rgba(0, 0, 0, 0.5);
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 9999;
            ">
                <div style="
                    background: white;
                    padding: 32px;
                    border-radius: 16px;
                    max-width: 500px;
                    width: 90%;
                ">
                    <h2>{title}</h2>
                    <p>{content}</p>
                </div>
            </div>
        """, unsafe_allow_html=True)


def render_loading_spinner(message: str = "Loading..."):
    """Render a loading spinner"""
    with st.spinner(message):
        import time
        time.sleep(0.5)
