# Bookit - Appointment Booking System

A comprehensive Django-based appointment booking system with separate interfaces for clients and service providers.

## ✅ Complete Feature List

### 👤 Customer (Client) Features
- ✅ User registration and login
- ✅ Browse available salons/doctors/providers
- ✅ View provider profiles, services, and working hours
- ✅ Book appointments with service selection
- ✅ Manage bookings (view, reschedule, cancel)
- ✅ Rate and review service providers
- ✅ View appointment history

### 🏥 Service Provider (Doctor/Salon Owner) Features
- ✅ User registration and login
- ✅ Create & manage provider profile (description, services, working hours, location)
- ✅ View upcoming appointments with filtering
- ✅ Accept/Reject appointment requests
- ✅ Mark appointments as completed
- ✅ Update availability schedule (working hours)
- ✅ Analytics dashboard with comprehensive statistics:
  - Total/pending/confirmed/completed appointments
  - Today/Week/Month statistics
  - Reviews and rating breakdown
  - Revenue estimates
  - Appointment status distribution
- ✅ Manage services (add, edit)
- ✅ View and respond to reviews

### 👨‍💼 Admin Features
- ✅ Full Django admin interface
- ✅ Manage users and providers
- ✅ Monitor all bookings
- ✅ Handle disputes/cancellations
- ✅ Bulk actions on appointments
- ✅ Access system logs and reports
- ✅ Verify service providers

## 📦 Installation & Setup

### 1. Ensure Virtual Environment is Activated
```powershell
cd C:\Users\muzam\Desktop\Bookit
.\env\Scripts\Activate.ps1
```

### 2. Install Required Packages
```powershell
pip install -r requirements.txt
# OR manually:
pip install Django==5.2.7 Pillow
```

### 3. Navigate to Project Directory
```powershell
cd Bookit
```

### 4. Create Database Migrations
```powershell
python manage.py makemigrations
```

### 5. Apply Migrations
```powershell
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```powershell
python manage.py createsuperuser
# Follow prompts to create admin username, email, and password
```

### 7. Run Development Server
```powershell
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## 🚀 Quick Start Guide

### For Customers:
1. Go to `/users/register/` and register with role "Customer"
2. Browse providers at `/services/`
3. Click on a provider to see details and services
4. Click "Book Appointment" to schedule
5. View your appointments at `/appointments/my-appointments/`
6. After appointment completion, leave a review

### For Service Providers:
1. Go to `/users/register/` and register with role "Service Provider"
2. Create your provider profile at `/services/create/`
3. Add services to your profile
4. Set working hours for each day
5. View dashboard at `/services/dashboard/` for analytics
6. Manage appointments at `/appointments/provider-appointments/`
7. Accept/reject/complete appointments as needed

### For Admins:
1. Go to `/admin/` and login with superuser credentials
2. Manage all aspects of the system:
   - Users and their roles
   - Service providers and verification
   - All appointments
   - Reviews and ratings

## 📁 Project Structure

```
Bookit/
├── users/              # User authentication, profiles, roles
│   ├── models.py       # User, CustomerProfile models
│   ├── views.py        # Registration, login, logout
│   ├── forms.py        # Registration forms
│   └── urls.py         # User-related URLs
│
├── services/           # Service providers and services
│   ├── models.py       # ServiceProvider, Service models
│   ├── views.py        # Provider listing, detail, dashboard, analytics
│   ├── forms.py        # Provider and service forms
│   └── urls.py         # Service-related URLs
│
├── appointments/       # Booking logic and schedule
│   ├── models.py       # Appointment model
│   ├── views.py        # Booking, management, status updates
│   ├── forms.py        # Appointment booking form
│   └── urls.py         # Appointment-related URLs
│
├── reviews/            # Reviews and ratings
│   ├── models.py       # Review model
│   ├── views.py        # Review creation
│   ├── forms.py        # Review form
│   └── urls.py         # Review-related URLs
│
├── templates/          # HTML templates
│   ├── base.html       # Base template with navigation
│   ├── home.html       # Homepage
│   ├── users/          # Authentication templates
│   ├── services/       # Provider listing, detail, dashboard
│   ├── appointments/   # Booking and management templates
│   └── reviews/        # Review templates
│
└── static/             # Static files (CSS, JS, images)
```

## 🔗 Key URLs

| URL | Description |
|-----|-------------|
| `/` | Homepage |
| `/users/register/` | User registration |
| `/users/login/` | User login |
| `/users/logout/` | User logout |
| `/services/` | Browse all providers |
| `/services/<id>/` | Provider details |
| `/services/dashboard/` | Provider analytics dashboard |
| `/services/create/` | Create provider profile |
| `/appointments/book/` | Book an appointment |
| `/appointments/my-appointments/` | Customer's appointments |
| `/appointments/provider-appointments/` | Provider's appointments |
| `/reviews/provider/<id>/add/` | Add a review |
| `/admin/` | Django admin panel |

## 🎨 Technologies Used

- **Django 5.2.7** - Web framework
- **Bootstrap 5.3.0** - UI framework
- **Pillow** - Image processing
- **SQLite** - Database (default, can be changed to PostgreSQL for production)

## 📊 Analytics Dashboard Features

The provider dashboard (`/services/dashboard/`) includes:
- **Statistics Cards**: Total, pending, completed appointments; average rating
- **Time-based Metrics**: Today, this week, this month
- **Upcoming Appointments**: Next 7 days with customer and service details
- **Rating Breakdown**: Visual breakdown of 1-5 star ratings
- **Status Distribution**: Chart showing appointment statuses
- **Recent Reviews**: Latest customer feedback
- **Services Overview**: Total and active services count

## 🔐 Security Features

- Role-based access control (Customer, Provider, Admin)
- CSRF protection
- User authentication required for protected views
- Permission checks on all actions
- Secure password validation

## 📝 Notes

- Image uploads are stored in the `media/` directory
- Static files are collected in `staticfiles/` for production
- For production deployment:
  - Change `DEBUG = False` in settings.py
  - Update `SECRET_KEY` with a secure random value
  - Set `ALLOWED_HOSTS` appropriately
  - Consider using PostgreSQL instead of SQLite
  - Set up proper static file serving
  - Configure media file serving

## 🐛 Troubleshooting

### Pillow Installation Issues
If you encounter Pillow installation errors:
```powershell
# Try using pip with --upgrade
pip install --upgrade Pillow

# Or install pre-built wheel
pip install --only-binary :all: Pillow
```

### Migration Issues
If migrations fail:
```powershell
# Delete migration files (except __init__.py) and recreate
python manage.py makemigrations
python manage.py migrate
```

### Static Files Not Loading
```powershell
python manage.py collectstatic
```

---

**Ready to use!** All core requirements have been implemented. The system provides a complete booking solution with separate interfaces for customers and service providers, plus comprehensive admin features.
