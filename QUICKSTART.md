# Quick Start Guide - Abhilasha Foundation Website

## System Requirements
- Windows 10/11, macOS, or Linux
- Python 3.8 or higher
- MySQL 5.7 or higher
- 500MB free disk space

## Installation Steps

### Option 1: Quick Setup (Windows)

1. **Open Command Prompt** and navigate to the project folder:
   ```
   cd c:\Users\vivad\OneDrive\Desktop\My Portfolio\Project 3\abhilasha_foundation
   ```

2. **Run the setup script**:
   ```
   setup.bat
   ```

3. **Create superuser** (when prompted):
   ```
   python manage.py createsuperuser
   ```

4. **Start the server**:
   ```
   venv\Scripts\activate
   python manage.py runserver
   ```

5. **Open your browser** and go to:
   - Website: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

### Option 2: Manual Setup (Windows/Mac/Linux)

1. **Create virtual environment**:
   ```
   python -m venv venv
   ```

2. **Activate virtual environment**:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Create MySQL database**:
   ```sql
   CREATE DATABASE abhilasha_foundation;
   ```

5. **Run migrations**:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**:
   ```
   python manage.py createsuperuser
   ```

7. **Load sample data** (optional):
   ```
   python manage.py load_sample_data
   ```

8. **Start server**:
   ```
   python manage.py runserver
   ```

## File Structure

```
abhilasha_foundation/
├── config/                    # Django configuration
├── foundation/                # Main app
│   ├── models.py             # Database models
│   ├── views.py              # Page logic
│   ├── urls.py               # Routes
│   ├── admin.py              # Admin config
│   ├── templates/            # HTML files
│   │   ├── base.html         # Layout template
│   │   ├── index.html        # Home page
│   │   ├── about.html        # About page
│   │   ├── events.html       # Events list
│   │   ├── volunteers.html   # Volunteers list
│   │   └── ...
│   └── static/               # CSS, JS, Images
│       ├── css/
│       ├── js/
│       └── images/
├── manage.py                 # Django CLI
├── requirements.txt          # Python packages
└── README.md                 # Full documentation
```

## Features Overview

### Home Page
- 🎯 Hero section with navigation
- 💫 Mission & Vision cards
- 📊 Impact statistics
- 📅 Upcoming events
- 👥 Featured volunteers
- 💝 Donation form
- 🎪 Call-to-action sections

### About Page
- 📖 Organization story
- 💎 Core values
- 🎯 Mission details
- 👁️ Vision statement
- 🚀 Key initiatives
- 💬 Founder message

### Events Page
- 📋 All events list
- 📅 Event details
- 📍 Location information
- 👥 Capacity details
- 🔗 Event links

### Volunteers Page
- ✍️ Registration form
- 👤 Volunteer profiles
- 🎯 Skill categorization
- 📞 Contact information
- ✨ Profile showcase

### Donation Section
- 💳 Multiple payment types
- 📝 Beautiful form
- ✅ Form validation
- 📧 Email confirmation

## Admin Panel

Access the admin dashboard at: **http://127.0.0.1:8000/admin/**

### What You Can Do:
- ✏️ Create/Edit events
- 👥 Manage volunteers
- 💰 View donations
- 🎯 Update mission & vision
- 📸 Manage images
- 📊 View statistics

## Customization

### Change Colors
Edit `foundation/static/css/style.css`:
```css
:root {
    --primary-color: #FF6B6B;      /* Red */
    --secondary-color: #4ECDC4;    /* Teal */
    --accent-color: #FFE66D;       /* Yellow */
    --dark-color: #2C3E50;         /* Dark */
}
```

### Add Your Content
1. Go to Admin Panel
2. Click on desired section (Events, Volunteers, etc.)
3. Click "Add"
4. Fill in details
5. Click "Save"

### Upload Images
- Add images in Admin Panel
- Or manually place in `foundation/static/images/`
- Reference with: `{% static 'images/name.jpg' %}`

## Database Models

### Event
```
- Title (required)
- Description (required)
- Date & Time (required)
- Location (required)
- Image (optional)
- Capacity (required)
```

### Volunteer
```
- First Name (required)
- Last Name (required)
- Email (required)
- Phone (required)
- Skills (required) - Teaching, Healthcare, Construction, IT, etc.
- Bio (optional)
- Availability (required)
- Image (optional)
```

### Donation
```
- Donor Name (required)
- Donor Email (required)
- Amount (required)
- Type: One-time, Monthly, Annual
- Message (optional)
```

## Common Commands

```bash
# Start development server
python manage.py runserver

# Create database tables
python manage.py migrate

# Create new database changes
python manage.py makemigrations

# Create admin user
python manage.py createsuperuser

# Load sample data
python manage.py load_sample_data

# Collect static files
python manage.py collectstatic

# Access Django shell
python manage.py shell

# Run tests
python manage.py test

# Backup database
mysqldump -u root abhilasha_foundation > backup.sql

# Restore database
mysql -u root abhilasha_foundation < backup.sql
```

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'django'"
**Solution**: Activate virtual environment and install requirements
```
pip install -r requirements.txt
```

### Error: "MySQL connection denied"
**Solution**: Check your MySQL credentials in `config/settings.py`
```python
'USER': 'root',           # Your username
'PASSWORD': 'password',   # Your password
```

### Error: "Database does not exist"
**Solution**: Create the database
```sql
CREATE DATABASE abhilasha_foundation;
```

### Port 8000 already in use
**Solution**: Use a different port
```
python manage.py runserver 8001
```

### Images not showing
**Solution**: Run collectstatic
```
python manage.py collectstatic --noinput
```

## Performance Tips

1. **Enable Caching**: Configure cache in settings.py
2. **Optimize Images**: Compress images before uploading
3. **Use CDN**: For static files in production
4. **Database Indexing**: Add indexes to frequently searched fields
5. **Lazy Loading**: Images load only when visible

## Security Checklist

- ✅ Change `SECRET_KEY` in production
- ✅ Set `DEBUG = False` in production
- ✅ Use HTTPS in production
- ✅ Set strong database password
- ✅ Keep Django updated
- ✅ Use environment variables for sensitive data
- ✅ Configure CORS properly
- ✅ Validate all user inputs

## Deployment

### Simple Deployment with PythonAnywhere:
1. Create account at pythonanywhere.com
2. Upload project files
3. Set up virtual environment
4. Configure Django settings
5. Set up MySQL database
6. Configure web app

### Advanced Deployment with Heroku:
1. Create Heroku account
2. Install Heroku CLI
3. Run `heroku create abhilasha-foundation`
4. Configure environment variables
5. Deploy: `git push heroku main`

## Support Resources

- Django Docs: https://docs.djangoproject.com/
- jQuery Docs: https://api.jquery.com/
- MySQL Docs: https://dev.mysql.com/doc/
- Bootstrap: https://getbootstrap.com/
- Stack Overflow: https://stackoverflow.com/

## Contact & Support

For issues or questions:
- Email: contact@abhilasha.org
- GitHub Issues: [Project Repository]
- Documentation: See README.md

---

**Happy Coding! 🚀**
