# 🚀 Quick Setup Guide

Follow these steps to get your NexGenSolution LMS up and running in minutes!

## Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Set Up Supabase

### 2.1 Create a Supabase Project
1. Go to [https://supabase.com](https://supabase.com)
2. Click "Start your project"
3. Create a new organization (if needed)
4. Create a new project
5. Wait for the project to be set up (2-3 minutes)

### 2.2 Get Your API Credentials
1. Go to **Project Settings** (gear icon in sidebar)
2. Click on **API** in the settings menu
3. Copy these two values:
   - **Project URL** (looks like: https://xxxxx.supabase.co)
   - **anon public** key (under "Project API keys")

### 2.3 Set Up the Database
1. Go to **SQL Editor** in the left sidebar
2. Click **New query**
3. Open the file `database/schema.sql` from this project
4. Copy all the SQL code
5. Paste it into the Supabase SQL Editor
6. Click **Run** (or press Ctrl/Cmd + Enter)
7. Wait for "Success. No rows returned" message

## Step 3: Configure the Application

### 3.1 Create Secrets File
1. Make sure you have a `.streamlit` folder in your project root
2. Create a file named `secrets.toml` inside `.streamlit/`
3. Add your Supabase credentials:

```toml
SUPABASE_URL = "https://your-project-id.supabase.co"
SUPABASE_KEY = "your-anon-public-key-here"
```

**Important:** Replace the placeholder values with your actual credentials from Step 2.2

## Step 4: Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser at `http://localhost:8501`

## Step 5: Create Your First User

1. Click on **Sign Up** on the landing page
2. Fill in your details:
   - Full Name
   - Email Address
   - Password (must be at least 8 characters with uppercase, lowercase, and numbers)
   - Select your role (Student or Instructor)
3. Check "I agree to the Terms of Service"
4. Click **Create Account**
5. Check your email for verification (Supabase sends this automatically)
6. Click the verification link in the email
7. Return to the app and click **Sign In**

## Step 6: Create an Admin User (Optional)

If you need admin access, you can manually update a user's role in Supabase:

1. Go to your Supabase project
2. Click **Table Editor** in the sidebar
3. Select the **profiles** table
4. Find your user record
5. Click on the **role** field
6. Change it from "student" or "instructor" to "admin"
7. Sign out and sign back in to the app

## Troubleshooting

### "Failed to connect to database"
- Check that your `SUPABASE_URL` and `SUPABASE_KEY` are correct in `.streamlit/secrets.toml`
- Make sure there are no extra spaces or quotes around the values
- Verify your Supabase project is active

### "ModuleNotFoundError"
- Run `pip install -r requirements.txt` again
- Make sure you're in the correct directory
- Try creating a virtual environment first

### "No module named 'services'"
- Make sure you're running the app from the project root directory
- Check that the folder structure is intact

### Email verification not received
- Check your spam folder
- In Supabase, go to **Authentication** → **Email Templates** to customize
- For development, you can disable email verification in Supabase settings

## Next Steps

### For Instructors
1. Navigate to **My Courses** from the dashboard
2. Click **Create New Course**
3. Fill in course details
4. Start adding content and assignments

### For Students
1. Browse available courses
2. Enroll in courses you're interested in
3. Access course materials and assignments
4. Submit assignments and track your grades

### For Admins
1. Access the **Admin Panel** from the sidebar
2. Manage users, courses, and system settings
3. View platform analytics
4. Configure system preferences

## Support

If you encounter any issues:
1. Check the main `README.md` for detailed documentation
2. Review the error message carefully
3. Check Supabase logs in the project dashboard
4. Open an issue on GitHub with details about the error

---

**Congratulations!** 🎉 Your LMS is now ready to use!
