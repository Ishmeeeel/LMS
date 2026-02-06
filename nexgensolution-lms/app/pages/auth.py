"""
Authentication Page
Handles user sign in and sign up
"""
import streamlit as st
from services.supabase_client import SupabaseService
from utils.helpers import validate_email, validate_password, init_session_state
from utils.styles import get_custom_css

# Page configuration
st.set_page_config(
    page_title="Authentication - NexGenSolution LMS",
    page_icon="🔐",
    layout="centered"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Initialize
init_session_state()
db = SupabaseService()

# Header
st.markdown("""
    <div style="text-align: center; margin-bottom: 40px;">
        <h1 style="color: white; font-size: 48px; margin-bottom: 8px;">
            🎓 NexGenSolution LMS
        </h1>
        <p style="color: rgba(255, 255, 255, 0.9); font-size: 18px;">
            Sign in to continue your learning journey
        </p>
    </div>
""", unsafe_allow_html=True)

# Create tabs for Sign In and Sign Up
tab1, tab2 = st.tabs(["🔐 Sign In", "📝 Sign Up"])

# Sign In Tab
with tab1:
    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.form("signin_form", clear_on_submit=False):
        st.markdown("### Welcome Back!")
        st.markdown("<br>", unsafe_allow_html=True)
        
        email = st.text_input("📧 Email Address", placeholder="your.email@example.com")
        password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        with col1:
            remember_me = st.checkbox("Remember me")
        with col2:
            submitted = st.form_submit_button("Sign In", use_container_width=True, type="primary")
        
        if submitted:
            # Validation
            if not email or not password:
                st.error("❌ Please fill in all fields")
            elif not validate_email(email):
                st.error("❌ Please enter a valid email address")
            else:
                with st.spinner("Signing in..."):
                    result = db.sign_in(email, password)
                    
                    if result["success"]:
                        # Set session state
                        st.session_state.authenticated = True
                        st.session_state.user = result["user"]
                        st.session_state.profile = result["profile"]
                        
                        st.success("✅ Sign in successful! Redirecting...")
                        st.balloons()
                        
                        # Redirect based on role
                        import time
                        time.sleep(1)
                        st.switch_page("app/pages/dashboard.py")
                    else:
                        st.error(f"❌ {result['message']}")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: rgba(255, 255, 255, 0.7);'>Forgot your password? <a href='#' style='color: white;'>Reset it here</a></p>", unsafe_allow_html=True)

# Sign Up Tab
with tab2:
    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.form("signup_form", clear_on_submit=False):
        st.markdown("### Create Your Account")
        st.markdown("<br>", unsafe_allow_html=True)
        
        full_name = st.text_input("👤 Full Name", placeholder="John Doe")
        email = st.text_input("📧 Email Address", placeholder="your.email@example.com", key="signup_email")
        
        col1, col2 = st.columns(2)
        with col1:
            password = st.text_input("🔒 Password", type="password", placeholder="Create a password", key="signup_password")
        with col2:
            confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Confirm password")
        
        role = st.selectbox(
            "👥 I am a...",
            ["student", "instructor"],
            format_func=lambda x: "🎓 Student" if x == "student" else "👨‍🏫 Instructor"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        agree_terms = st.checkbox("I agree to the Terms of Service and Privacy Policy")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        submitted = st.form_submit_button("Create Account", use_container_width=True, type="primary")
        
        if submitted:
            # Validation
            if not all([full_name, email, password, confirm_password]):
                st.error("❌ Please fill in all fields")
            elif not validate_email(email):
                st.error("❌ Please enter a valid email address")
            elif password != confirm_password:
                st.error("❌ Passwords do not match")
            elif not agree_terms:
                st.error("❌ Please agree to the Terms of Service")
            else:
                # Validate password strength
                pwd_validation = validate_password(password)
                if not pwd_validation["valid"]:
                    st.error(f"❌ {pwd_validation['message']}")
                else:
                    with st.spinner("Creating your account..."):
                        user_data = {
                            "full_name": full_name,
                            "role": role
                        }
                        
                        result = db.sign_up(email, password, user_data)
                        
                        if result["success"]:
                            st.success("✅ " + result["message"])
                            st.info("💡 Please check your email to verify your account before signing in.")
                            st.balloons()
                        else:
                            st.error(f"❌ {result['message']}")

# Back to home
st.markdown("<br><br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    if st.button("🏠 Back to Home", use_container_width=True):
        st.session_state.show_auth = None
        st.switch_page("app.py")
