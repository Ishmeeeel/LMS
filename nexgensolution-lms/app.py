"""
NexGenSolution LMS - Main Application
A professional Learning Management System built with Streamlit and Supabase
"""
import streamlit as st
from utils.helpers import init_session_state
from utils.styles import get_custom_css

# Page configuration
st.set_page_config(
    page_title="NexGenSolution LMS",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Initialize session state
init_session_state()

# Landing page
def show_landing_page():
    """Display the landing page for non-authenticated users"""
    
    # Header
    st.markdown("""
        <div style="text-align: center; padding: 60px 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 16px; margin-bottom: 40px;">
            <h1 style="color: white; font-size: 48px; margin-bottom: 16px;">
                🎓 NexGenSolution LMS
            </h1>
            <p style="color: rgba(255, 255, 255, 0.9); font-size: 20px; max-width: 600px; margin: 0 auto;">
                The modern Learning Management System for the future of education
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Features
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 48px; margin-bottom: 16px;">📚</div>
                <h3>Comprehensive Courses</h3>
                <p style="color: #6b7280;">Access a wide range of courses tailored to your learning needs</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 48px; margin-bottom: 16px;">👨‍🏫</div>
                <h3>Expert Instructors</h3>
                <p style="color: #6b7280;">Learn from experienced professionals in their fields</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="custom-card" style="text-align: center;">
                <div style="font-size: 48px; margin-bottom: 16px;">📊</div>
                <h3>Track Progress</h3>
                <p style="color: #6b7280;">Monitor your learning journey with detailed analytics</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Call to action
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
            <div class="custom-card" style="text-align: center; padding: 40px;">
                <h2 style="margin-bottom: 24px;">Get Started Today</h2>
                <p style="color: #6b7280; margin-bottom: 32px;">
                    Join thousands of learners and start your educational journey
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🔐 Sign In", use_container_width=True, type="primary"):
                st.session_state.show_auth = "signin"
                st.rerun()
        with col_b:
            if st.button("📝 Sign Up", use_container_width=True):
                st.session_state.show_auth = "signup"
                st.rerun()
    
    # Footer
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
        <div style="text-align: center; color: white; padding: 20px;">
            <p>© 2026 NexGenSolution LMS. All rights reserved.</p>
        </div>
    """, unsafe_allow_html=True)


# Main app logic
if not st.session_state.authenticated:
    # Show authentication page if requested, otherwise show landing page
    if st.session_state.get("show_auth"):
        # Redirect to auth page
        st.switch_page("app/pages/auth.py")
    else:
        show_landing_page()
else:
    # Redirect to dashboard for authenticated users
    st.switch_page("app/pages/dashboard.py")
