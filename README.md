# Abhilasha Foundation - NGO/Charity Website

A modern, responsive NGO/Charity website built with Django, HTML5, CSS3, JavaScript, jQuery, and MySQL.

## Features

- ✨ **Modern & Responsive Design** - Mobile-first design that works on all devices
- 🎨 **Stunning Animations** - HTML animations, CSS animations, and interactive effects
- 💝 **Donation System** - Beautiful donation form with multiple donation types
- 👥 **Volunteer Management** - Volunteer registration and profile system
- 📅 **Event Management** - Display upcoming events and activities
- 🎯 **Mission & Vision** - Showcase foundation's purpose and goals
- 📊 **Impact Statistics** - Display donation metrics and volunteer count
- 🎟️ **Responsive Tiles** - Card-based layouts with hover effects
- 📱 **Mobile Optimization** - Perfect on screens of all sizes
- 🔒 **Admin Dashboard** - Django admin for managing content

## Tech Stack

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3, JavaScript, jQuery
- **Database**: MySQL
- **Additional Libraries**: 
  - django-cors-headers
  - Pillow (image processing)
  - python-decouple

## Installation

### Prerequisites
- Python 3.8+
- MySQL 5.7+
- pip and virtualenv

### Step 1: Clone/Download the Project

```bash
cd c:\Users\vivad\OneDrive\Desktop\My Portfolio\Project 3\abhilasha_foundation
```

### Step 2: Create and Activate Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Create MySQL Database

```sql
CREATE DATABASE abhilasha_foundation;
```

### Step 5: Configure Database Settings

Edit `config/settings.py` and update the database configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'abhilasha_foundation',
        'USER': 'root',        # Your MySQL username
        'PASSWORD': '',        # Your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### Step 6: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin user.

### Step 8: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 9: Run Development Server

```bash
python manage.py runserver
```

The website will be available at: `http://127.0.0.1:8000/`

## Access Admin Panel

Visit `http://127.0.0.1:8000/admin/` and log in with your superuser credentials.

## Project Structure

```
abhilasha_foundation/
├── config/                      # Project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # URL configuration
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
├── foundation/                  # Main application
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── urls.py                 # App URLs
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── templates/              # HTML templates
│   │   ├── base.html           # Base template
│   │   ├── index.html          # Home page
│   │   ├── about.html          # About page
│   │   ├── events.html         # Events listing
│   │   ├── event_detail.html   # Event details
│   │   ├── volunteers.html     # Volunteers listing
│   │   └── volunteer_detail.html# Volunteer profile
│   └── static/
│       ├── css/
│       │   ├── style.css       # Main styles
│       │   └── animations.css  # Animation styles
│       ├── js/
│       │   ├── main.js         # Main JavaScript
│       │   └── animations.js   # Animation scripts
│       └── images/             # Image assets
├── manage.py                    # Django management
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Database Models

### Event
- Title, Description
- Date & Time
- Location
- Image
- Capacity

### Volunteer
- First Name, Last Name
- Email, Phone
- Skills
- Bio, Availability
- Profile Image
- Joined Date

### Donation
- Donor Name & Email
- Amount
- Donation Type (One-time, Monthly, Annual)
- Message
- Created Date

### Mission & Vision
- Title
- Description
- Icon Image

## Features Overview

### Home Page
- Hero section with call-to-action
- Mission & Vision cards
- Impact statistics
- Upcoming events showcase
- Featured volunteers
- Donation form
- Call-to-action section

### About Page
- Organization story
- Core values
- Mission & Vision details
- Key initiatives
- Founder message

### Events Page
- List of all events
- Event cards with details
- Individual event pages with full information
- Event meta information (date, location, capacity)

### Volunteers Page
- Volunteer registration form
- Benefits of volunteering
- List of volunteers
- Individual volunteer profiles
- Contact information

### Donation System
- Multiple donation types
- Beautiful form interface
- Form validation
- Success/Error messages

## Customization

### Colors
Edit the CSS variables in `foundation/static/css/style.css`:

```css
:root {
    --primary-color: #FF6B6B;
    --secondary-color: #4ECDC4;
    --accent-color: #FFE66D;
    --dark-color: #2C3E50;
    --light-color: #ECF0F1;
}
```

### Adding Images
1. Place images in `foundation/static/images/`
2. Reference them in templates using `{% static 'images/filename.jpg' %}`

### Adding Content via Admin
1. Go to `http://localhost:8000/admin/`
2. Add missions, visions, events, and volunteers
3. Content will automatically appear on the website

## API Endpoints

### Donations
- `POST /api/donate/` - Submit donation form

### Volunteers
- `POST /api/volunteer/` - Submit volunteer registration

## Responsive Breakpoints

- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: Below 768px

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance Optimization

- Image optimization with Pillow
- CSS minification
- JavaScript optimization
- Database query optimization
- Static file caching

## Security Features

- CSRF protection
- SQL injection prevention
- XSS protection
- CORS configuration
- Input validation

## Deployment

### For Production:
1. Set `DEBUG = False` in settings.py
2. Set a secure `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Set up proper database credentials
5. Use a production WSGI server (Gunicorn, etc.)
6. Set up SSL/TLS certificate
7. Configure static and media file serving

## Support & Documentation

For more information on Django: https://www.djangoproject.com/
For Bootstrap classes: https://getbootstrap.com/

## License

This project is open-source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Contact

For questions or support, please contact: contact@abhilasha.org

---

**Developed for Abhilasha Foundation** - Making a Positive Impact in Society
