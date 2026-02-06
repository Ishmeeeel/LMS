# 🎓 NexGenSolution LMS

A professional, production-ready Learning Management System built with Streamlit and Supabase.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

## ✨ Features

### For Students
- 📚 **Course Enrollment** - Browse and enroll in courses
- 📝 **Assignment Submission** - Submit assignments and track progress
- 📊 **Grade Tracking** - View grades and academic performance
- 🎯 **Progress Monitoring** - Track learning progress across courses

### For Instructors
- 📚 **Course Creation** - Create and manage courses
- 📝 **Assignment Management** - Create and grade assignments
- 👥 **Student Management** - View enrolled students and their progress
- 📊 **Analytics** - Track course performance and student engagement

### For Administrators
- 👥 **User Management** - Manage all users (students, instructors, admins)
- 📚 **Course Oversight** - Monitor all courses across the platform
- 📊 **Platform Analytics** - View system-wide statistics and insights
- ⚙️ **System Configuration** - Configure platform settings

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A Supabase account (free tier available at [supabase.com](https://supabase.com))
- Git (optional, for cloning the repository)

### Installation

1. **Clone or Download the Project**
   ```bash
   git clone <repository-url>
   cd nexgensolution-lms
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Up Supabase**

   a. Create a new project at [supabase.com](https://supabase.com)
   
   b. Go to **Project Settings** → **API** and copy:
      - Project URL
      - `anon` public API key
   
   c. Go to **SQL Editor** and run the SQL from `database/schema.sql` to create all tables

4. **Configure Application**

   Create `.streamlit/secrets.toml` file:
   ```toml
   SUPABASE_URL = "your_supabase_project_url"
   SUPABASE_KEY = "your_supabase_anon_key"
   ```

5. **Run the Application**
   ```bash
   streamlit run app.py
   ```

6. **Access the Application**
   
   Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure

```
nexgensolution-lms/
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .streamlit/
│   ├── config.toml                # Streamlit configuration
│   └── secrets.toml               # Supabase credentials (create this)
├── app/
│   └── pages/                     # Application pages
│       ├── auth.py                # Authentication (sign in/up)
│       ├── dashboard.py           # User dashboard
│       ├── course.py              # Course management
│       ├── admin.py               # Admin panel
│       ├── instructor.py          # Instructor management
│       ├── grades.py              # Grade management
│       └── profile.py             # User profile
├── services/
│   └── supabase_client.py         # Supabase service layer
├── utils/
│   ├── helpers.py                 # Helper functions
│   └── styles.py                  # Custom CSS styles
├── components/
│   └── ui_components.py           # Reusable UI components
└── database/
    └── schema.sql                 # Database schema
```

## 🎨 Features in Detail

### Authentication System
- Secure user registration and login
- Email verification
- Password strength validation
- Role-based access control (Admin, Instructor, Student)

### Course Management
- Create, edit, and delete courses
- Course categorization and filtering
- Enrollment tracking
- Course materials and resources

### Assignment System
- Create assignments with deadlines
- File upload support
- Submission tracking
- Grading and feedback

### Dashboard Analytics
- Role-specific dashboards
- Real-time statistics
- Interactive charts and graphs
- Activity tracking

### Professional UI/UX
- Modern, gradient-based design
- Responsive layout
- Custom animations and transitions
- Intuitive navigation

## 🔧 Configuration

### Environment Variables

Create a `.streamlit/secrets.toml` file with:

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-anon-key"
```

### Customization

**Colors and Themes**
- Edit `utils/styles.py` to customize colors, gradients, and styling
- Modify `.streamlit/config.toml` for Streamlit theme settings

**Database**
- Modify `database/schema.sql` to add or change tables
- Update `services/supabase_client.py` to add new service methods

## 👥 Default User Roles

The system supports three user roles:

1. **Admin** - Full system access
   - User management
   - Course oversight
   - System configuration
   - Analytics and reporting

2. **Instructor** - Course management
   - Create and manage courses
   - Grade assignments
   - View student progress
   - Course analytics

3. **Student** - Learning access
   - Enroll in courses
   - Submit assignments
   - View grades
   - Track progress

## 📊 Database Schema

The application uses the following main tables:

- `profiles` - User profiles and roles
- `courses` - Course information
- `enrollments` - Student course enrollments
- `assignments` - Course assignments
- `submissions` - Assignment submissions
- `course_materials` - Course content
- `announcements` - Course announcements
- `reviews` - Course reviews and ratings

See `database/schema.sql` for complete schema definition.

## 🔒 Security

- Row Level Security (RLS) enabled on all tables
- Authentication handled by Supabase Auth
- Password hashing and secure storage
- API key protection
- Input validation and sanitization

## 🚀 Deployment

### Streamlit Community Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Deploy your app
4. Add secrets in the Streamlit dashboard

### Heroku

```bash
heroku create your-app-name
git push heroku main
heroku config:set SUPABASE_URL=your_url
heroku config:set SUPABASE_KEY=your_key
```

### Docker

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 🛠️ Development

### Adding New Pages

1. Create a new file in `app/pages/`
2. Follow the existing page structure
3. Import necessary utilities and components
4. Add navigation in `components/ui_components.py`

### Adding New Features

1. Update database schema in `database/schema.sql`
2. Add service methods in `services/supabase_client.py`
3. Create UI components in `components/ui_components.py`
4. Implement in relevant page files

## 📝 API Reference

### Supabase Service Methods

```python
# Authentication
db.sign_up(email, password, user_data)
db.sign_in(email, password)
db.sign_out()
db.get_current_user()

# Courses
db.create_course(course_data)
db.get_courses(filters)
db.update_course(course_id, updates)
db.delete_course(course_id)

# Enrollments
db.enroll_student(user_id, course_id)
db.get_student_courses(user_id)
db.get_course_students(course_id)

# Assignments
db.create_assignment(assignment_data)
db.get_assignments(course_id)
db.submit_assignment(submission_data)
db.grade_assignment(submission_id, grade, feedback)

# Analytics
db.get_dashboard_stats(user_id, role)
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Backend powered by [Supabase](https://supabase.com)
- Charts by [Plotly](https://plotly.com)
- Icons from various open-source collections

## 📞 Support

For support, email support@nexgensolution.com or open an issue on GitHub.

## 🎯 Roadmap

- [ ] Real-time messaging and chat
- [ ] Video conferencing integration
- [ ] Mobile app development
- [ ] Advanced analytics and AI insights
- [ ] Gamification features
- [ ] Certificate generation
- [ ] Payment integration
- [ ] Multi-language support

---

**Built with ❤️ for the future of education**

© 2026 NexGenSolution LMS. All rights reserved.
