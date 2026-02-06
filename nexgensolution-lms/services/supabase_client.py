"""
Supabase Client Service
Handles all Supabase connections and operations with caching and error handling
"""
import streamlit as st
from supabase import create_client, Client
from typing import Optional, Dict, Any, List
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@st.cache_resource
def get_client() -> Client:
    """
    Get or create a cached Supabase client instance
    
    Returns:
        Client: Authenticated Supabase client
    """
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception as e:
        logger.error(f"Failed to create Supabase client: {e}")
        st.error("Failed to connect to database. Please check configuration.")
        st.stop()


class SupabaseService:
    """Service class for Supabase operations"""
    
    def __init__(self):
        self.client = get_client()
    
    # ==================== AUTH METHODS ====================
    
    def sign_up(self, email: str, password: str, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Register a new user
        
        Args:
            email: User email
            password: User password
            user_data: Additional user metadata
            
        Returns:
            Dict containing user info or error
        """
        try:
            # Sign up user
            auth_response = self.client.auth.sign_up({
                "email": email,
                "password": password,
                "options": {
                    "data": user_data
                }
            })
            
            if auth_response.user:
                # Create profile
                profile_data = {
                    "user_id": auth_response.user.id,
                    "email": email,
                    "full_name": user_data.get("full_name"),
                    "role": user_data.get("role", "student"),
                    "created_at": "now()"
                }
                
                self.client.table("profiles").insert(profile_data).execute()
                
                return {
                    "success": True,
                    "user": auth_response.user,
                    "message": "Registration successful! Please check your email to verify your account."
                }
            else:
                return {"success": False, "message": "Registration failed"}
                
        except Exception as e:
            logger.error(f"Sign up error: {e}")
            return {"success": False, "message": str(e)}
    
    def sign_in(self, email: str, password: str) -> Dict[str, Any]:
        """
        Sign in a user
        
        Args:
            email: User email
            password: User password
            
        Returns:
            Dict containing session info or error
        """
        try:
            response = self.client.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            
            if response.user:
                # Get user profile
                profile = self.client.table("profiles")\
                    .select("*")\
                    .eq("user_id", response.user.id)\
                    .single()\
                    .execute()
                
                return {
                    "success": True,
                    "user": response.user,
                    "profile": profile.data,
                    "session": response.session
                }
            else:
                return {"success": False, "message": "Invalid credentials"}
                
        except Exception as e:
            logger.error(f"Sign in error: {e}")
            return {"success": False, "message": "Invalid email or password"}
    
    def sign_out(self) -> bool:
        """Sign out current user"""
        try:
            self.client.auth.sign_out()
            return True
        except Exception as e:
            logger.error(f"Sign out error: {e}")
            return False
    
    def get_current_user(self) -> Optional[Dict[str, Any]]:
        """Get current authenticated user"""
        try:
            user = self.client.auth.get_user()
            if user:
                profile = self.client.table("profiles")\
                    .select("*")\
                    .eq("user_id", user.id)\
                    .single()\
                    .execute()
                return {"user": user, "profile": profile.data}
            return None
        except:
            return None
    
    # ==================== COURSE METHODS ====================
    
    def create_course(self, course_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new course"""
        try:
            response = self.client.table("courses").insert(course_data).execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Create course error: {e}")
            return {"success": False, "message": str(e)}
    
    def get_courses(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get courses with optional filters"""
        try:
            query = self.client.table("courses").select("*")
            
            if filters:
                for key, value in filters.items():
                    query = query.eq(key, value)
            
            response = query.execute()
            return response.data
        except Exception as e:
            logger.error(f"Get courses error: {e}")
            return []
    
    def update_course(self, course_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update a course"""
        try:
            response = self.client.table("courses")\
                .update(updates)\
                .eq("id", course_id)\
                .execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Update course error: {e}")
            return {"success": False, "message": str(e)}
    
    def delete_course(self, course_id: str) -> bool:
        """Delete a course"""
        try:
            self.client.table("courses").delete().eq("id", course_id).execute()
            return True
        except Exception as e:
            logger.error(f"Delete course error: {e}")
            return False
    
    # ==================== ENROLLMENT METHODS ====================
    
    def enroll_student(self, user_id: str, course_id: str) -> Dict[str, Any]:
        """Enroll a student in a course"""
        try:
            enrollment_data = {
                "user_id": user_id,
                "course_id": course_id,
                "enrolled_at": "now()",
                "status": "active"
            }
            response = self.client.table("enrollments").insert(enrollment_data).execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Enrollment error: {e}")
            return {"success": False, "message": str(e)}
    
    def get_student_courses(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all courses a student is enrolled in"""
        try:
            response = self.client.table("enrollments")\
                .select("*, courses(*)")\
                .eq("user_id", user_id)\
                .execute()
            return response.data
        except Exception as e:
            logger.error(f"Get student courses error: {e}")
            return []
    
    def get_course_students(self, course_id: str) -> List[Dict[str, Any]]:
        """Get all students enrolled in a course"""
        try:
            response = self.client.table("enrollments")\
                .select("*, profiles(*)")\
                .eq("course_id", course_id)\
                .execute()
            return response.data
        except Exception as e:
            logger.error(f"Get course students error: {e}")
            return []
    
    # ==================== ASSIGNMENT METHODS ====================
    
    def create_assignment(self, assignment_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new assignment"""
        try:
            response = self.client.table("assignments").insert(assignment_data).execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Create assignment error: {e}")
            return {"success": False, "message": str(e)}
    
    def get_assignments(self, course_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get assignments for a course"""
        try:
            query = self.client.table("assignments").select("*")
            if course_id:
                query = query.eq("course_id", course_id)
            response = query.execute()
            return response.data
        except Exception as e:
            logger.error(f"Get assignments error: {e}")
            return []
    
    def submit_assignment(self, submission_data: Dict[str, Any]) -> Dict[str, Any]:
        """Submit an assignment"""
        try:
            response = self.client.table("submissions").insert(submission_data).execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Submit assignment error: {e}")
            return {"success": False, "message": str(e)}
    
    def grade_assignment(self, submission_id: str, grade: float, feedback: str) -> Dict[str, Any]:
        """Grade a submission"""
        try:
            response = self.client.table("submissions")\
                .update({"grade": grade, "feedback": feedback, "graded_at": "now()"})\
                .eq("id", submission_id)\
                .execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Grade assignment error: {e}")
            return {"success": False, "message": str(e)}
    
    # ==================== ANALYTICS METHODS ====================
    
    def get_dashboard_stats(self, user_id: str, role: str) -> Dict[str, Any]:
        """Get dashboard statistics based on user role"""
        try:
            stats = {}
            
            if role == "admin":
                # Total users
                users = self.client.table("profiles").select("*", count="exact").execute()
                stats["total_users"] = users.count
                
                # Total courses
                courses = self.client.table("courses").select("*", count="exact").execute()
                stats["total_courses"] = courses.count
                
                # Total enrollments
                enrollments = self.client.table("enrollments").select("*", count="exact").execute()
                stats["total_enrollments"] = enrollments.count
                
            elif role == "instructor":
                # Instructor's courses
                courses = self.client.table("courses")\
                    .select("*", count="exact")\
                    .eq("instructor_id", user_id)\
                    .execute()
                stats["my_courses"] = courses.count
                
                # Students in instructor's courses
                enrollments = self.client.table("enrollments")\
                    .select("*, courses!inner(*)")\
                    .eq("courses.instructor_id", user_id)\
                    .execute()
                stats["total_students"] = len(enrollments.data)
                
            elif role == "student":
                # Student's enrollments
                enrollments = self.client.table("enrollments")\
                    .select("*", count="exact")\
                    .eq("user_id", user_id)\
                    .execute()
                stats["enrolled_courses"] = enrollments.count
                
                # Completed assignments
                submissions = self.client.table("submissions")\
                    .select("*", count="exact")\
                    .eq("user_id", user_id)\
                    .execute()
                stats["submitted_assignments"] = submissions.count
            
            return stats
        except Exception as e:
            logger.error(f"Get dashboard stats error: {e}")
            return {}
    
    # ==================== GENERIC METHODS ====================
    
    def get_table_data(self, table_name: str, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Generic method to get data from any table"""
        try:
            query = self.client.table(table_name).select("*")
            
            if filters:
                for key, value in filters.items():
                    query = query.eq(key, value)
            
            response = query.execute()
            return response.data
        except Exception as e:
            logger.error(f"Get table data error: {e}")
            return []
    
    def insert_data(self, table_name: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Generic method to insert data into any table"""
        try:
            response = self.client.table(table_name).insert(data).execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Insert data error: {e}")
            return {"success": False, "message": str(e)}
    
    def update_data(self, table_name: str, record_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Generic method to update data in any table"""
        try:
            response = self.client.table(table_name)\
                .update(updates)\
                .eq("id", record_id)\
                .execute()
            return {"success": True, "data": response.data}
        except Exception as e:
            logger.error(f"Update data error: {e}")
            return {"success": False, "message": str(e)}
    
    def delete_data(self, table_name: str, record_id: str) -> bool:
        """Generic method to delete data from any table"""
        try:
            self.client.table(table_name).delete().eq("id", record_id).execute()
            return True
        except Exception as e:
            logger.error(f"Delete data error: {e}")
            return False
