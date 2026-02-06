"""
Utility Functions
Common helper functions used across the application
"""
import streamlit as st
from datetime import datetime, timedelta
import re
from typing import Optional, Dict, Any
import hashlib


def init_session_state():
    """Initialize session state variables"""
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if "user" not in st.session_state:
        st.session_state.user = None
    if "profile" not in st.session_state:
        st.session_state.profile = None
    if "current_page" not in st.session_state:
        st.session_state.current_page = "app"


def is_authenticated() -> bool:
    """Check if user is authenticated"""
    return st.session_state.get("authenticated", False)


def get_user_role() -> Optional[str]:
    """Get current user's role"""
    if st.session_state.profile:
        return st.session_state.profile.get("role")
    return None


def require_auth(allowed_roles: Optional[list] = None):
    """
    Decorator to require authentication and optionally specific roles
    
    Args:
        allowed_roles: List of allowed roles (admin, instructor, student)
    """
    if not is_authenticated():
        st.warning("⚠️ Please log in to access this page.")
        st.stop()
    
    if allowed_roles:
        user_role = get_user_role()
        if user_role not in allowed_roles:
            st.error("🚫 You don't have permission to access this page.")
            st.stop()


def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_password(password: str) -> Dict[str, Any]:
    """
    Validate password strength
    
    Returns:
        Dict with 'valid' bool and 'message' string
    """
    if len(password) < 8:
        return {"valid": False, "message": "Password must be at least 8 characters long"}
    
    if not re.search(r'[A-Z]', password):
        return {"valid": False, "message": "Password must contain at least one uppercase letter"}
    
    if not re.search(r'[a-z]', password):
        return {"valid": False, "message": "Password must contain at least one lowercase letter"}
    
    if not re.search(r'\d', password):
        return {"valid": False, "message": "Password must contain at least one number"}
    
    return {"valid": True, "message": "Password is strong"}


def format_date(date_str: str, format: str = "%B %d, %Y") -> str:
    """Format date string to readable format"""
    try:
        if isinstance(date_str, str):
            date_obj = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        else:
            date_obj = date_str
        return date_obj.strftime(format)
    except:
        return date_str


def format_datetime(datetime_str: str) -> str:
    """Format datetime string to readable format"""
    try:
        if isinstance(datetime_str, str):
            dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
        else:
            dt = datetime_str
        return dt.strftime("%B %d, %Y at %I:%M %p")
    except:
        return datetime_str


def time_ago(date_str: str) -> str:
    """Convert date to 'time ago' format"""
    try:
        if isinstance(date_str, str):
            date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        else:
            date = date_str
        
        now = datetime.now(date.tzinfo)
        diff = now - date
        
        seconds = diff.total_seconds()
        
        if seconds < 60:
            return "just now"
        elif seconds < 3600:
            minutes = int(seconds / 60)
            return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
        elif seconds < 86400:
            hours = int(seconds / 3600)
            return f"{hours} hour{'s' if hours != 1 else ''} ago"
        elif seconds < 604800:
            days = int(seconds / 86400)
            return f"{days} day{'s' if days != 1 else ''} ago"
        else:
            weeks = int(seconds / 604800)
            return f"{weeks} week{'s' if weeks != 1 else ''} ago"
    except:
        return date_str


def calculate_grade_letter(score: float) -> str:
    """Convert numerical grade to letter grade"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def get_grade_color(score: float) -> str:
    """Get color for grade display"""
    if score >= 90:
        return "#10B981"  # Green
    elif score >= 80:
        return "#3B82F6"  # Blue
    elif score >= 70:
        return "#F59E0B"  # Orange
    elif score >= 60:
        return "#EF4444"  # Red
    else:
        return "#DC2626"  # Dark Red


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max length with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length].rsplit(' ', 1)[0] + "..."


def generate_color_from_string(text: str) -> str:
    """Generate a consistent color from a string (for avatars, etc.)"""
    hash_value = int(hashlib.md5(text.encode()).hexdigest(), 16)
    hue = hash_value % 360
    return f"hsl({hue}, 70%, 60%)"


def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def get_initials(name: str) -> str:
    """Get initials from full name"""
    parts = name.strip().split()
    if len(parts) == 1:
        return parts[0][0].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def success_message(message: str):
    """Display success message with custom styling"""
    st.success(f"✅ {message}")


def error_message(message: str):
    """Display error message with custom styling"""
    st.error(f"❌ {message}")


def warning_message(message: str):
    """Display warning message with custom styling"""
    st.warning(f"⚠️ {message}")


def info_message(message: str):
    """Display info message with custom styling"""
    st.info(f"ℹ️ {message}")


def clean_form_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """Remove None values and empty strings from form data"""
    return {k: v for k, v in data.items() if v is not None and v != ""}


def paginate_data(data: list, page: int = 1, per_page: int = 10) -> Dict[str, Any]:
    """
    Paginate a list of data
    
    Returns:
        Dict with 'data', 'page', 'total_pages', 'has_next', 'has_prev'
    """
    total = len(data)
    total_pages = (total + per_page - 1) // per_page
    start = (page - 1) * per_page
    end = start + per_page
    
    return {
        "data": data[start:end],
        "page": page,
        "per_page": per_page,
        "total": total,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1
    }
