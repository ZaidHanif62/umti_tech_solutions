# 🚀 SmartBiz - All-in-One Business Management Platform

![SmartBiz Banner](https://via.placeholder.com/1200x300/667eea/ffffff?text=SmartBiz+-+Business+Management+Platform)

**SmartBiz** is a modern, full-stack business management and marketplace platform that combines the best features of UrbanClap, Shopify, and Google Business Profile. It enables small businesses to create profiles, manage services/products, handle bookings, receive reviews, and view analytics - all in one place.

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0-green.svg)](https://www.djangoproject.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14-black.svg)](https://nextjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0-blue.svg)](https://www.typescriptlang.org/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.4-38bdf8.svg)](https://tailwindcss.com/)

---

## 🌟 Features

### Core Features (Must-Work ✅)
1. ✅ **User Authentication** - Signup/Login with JWT tokens
2. ✅ **Business Profiles** - Create and manage business listings
3. ✅ **Service Management** - Add/edit services with pricing
4. ✅ **Booking System** - Customers can book services online
5. ✅ **Dashboard Analytics** - Real-time business insights with charts
6. ✅ **Search & Filter** - Find businesses by name, city, category

### Additional Features
- 💳 **Payment Tracking** - Monitor payment status
- ⭐ **Reviews & Ratings** - Customer feedback system
- 📊 **Beautiful Charts** - Data visualization with Recharts
- 🎨 **Modern UI/UX** - Purple/pink gradient theme with animations
- 📱 **Fully Responsive** - Works on all devices
- 🔔 **Toast Notifications** - Real-time user feedback
- 🎭 **Framer Motion** - Smooth animations throughout

---

## 🛠️ Tech Stack

### Backend
- **Framework:** Django 5.0 + Django REST Framework
- **Authentication:** JWT (Simple JWT)
- **Database:** SQLite (Dev) / PostgreSQL (Production)
- **API:** RESTful API with proper serializers and viewsets

### Frontend
- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS 3.4
- **State Management:** React Context API + React Query
- **Animations:** Framer Motion
- **Charts:** Recharts
- **Icons:** Lucide React
- **HTTP Client:** Axios

---

## 📁 Project Structure
```
smartbiz/
├── backend/                    # Django Backend
│   ├── accounts/              # User authentication
│   ├── businesses/            # Business profiles
│   ├── services/              # Services/Products
│   ├── bookings/              # Booking system
│   ├── reviews/               # Reviews & ratings
│   ├── smartbiz_backend/      # Main settings
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/                   # Next.js Frontend
│   ├── app/                   # Pages & components
│   │   ├── businesses/        # Marketplace
│   │   ├── dashboard/         # Analytics dashboard
│   │   ├── login/             # Login page
│   │   ├── register/          # Registration
│   │   ├── my-bookings/       # Customer bookings
│   │   └── my-businesses/     # Business management
│   ├── lib/                   # Utilities & API
│   ├── types/                 # TypeScript types
│   ├── package.json
│   └── tailwind.config.ts
│
└── README.md
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- npm or yarn

### Backend Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/smartbiz.git
cd smartbiz/backend
```

2. **Create virtual environment**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create superuser**
```bash
python manage.py createsuperuser
```

6. **Load sample data (optional)**
```bash
Get-Content create_sample_data.py | python manage.py shell
```

7. **Run development server**
```bash
python manage.py runserver
```

Backend will run at: `http://127.0.0.1:8000`

### Frontend Setup

1. **Navigate to frontend**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Create environment file**
```bash
# Create .env.local
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

4. **Run development server**
```bash
npm run dev
```

Frontend will run at: `http://localhost:3000`

---

## 🧪 Running Tests

### Backend Tests (12 tests)
```bash
cd backend
python manage.py test
```

**Test Coverage:**
- ✅ User registration & authentication
- ✅ Business creation & listing
- ✅ Service management
- ✅ Booking system
- ✅ Authorization & permissions

---

## 📸 Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Marketplace
![Marketplace](screenshots/marketplace.png)

---

## 🔑 Test Accounts

### Customer Account
- **Email:** customer@test.com
- **Password:** password123

### Business Owner Account
- **Email:** owner@test.com
- **Password:** password123

---

## 🎯 API Endpoints

### Authentication
```
POST   /api/auth/register/          - User registration
POST   /api/auth/login/             - User login
POST   /api/auth/token/refresh/     - Refresh token
GET    /api/auth/profile/           - Get user profile
```

### Businesses
```
GET    /api/businesses/             - List all businesses
POST   /api/businesses/             - Create business
GET    /api/businesses/{slug}/      - Business details
GET    /api/businesses/analytics/   - Dashboard analytics
```

### Services
```
GET    /api/services/               - List services
POST   /api/services/               - Create service
GET    /api/services/{id}/          - Service details
```

### Bookings
```
GET    /api/bookings/               - List bookings
POST   /api/bookings/               - Create booking
GET    /api/bookings/my-bookings/   - Customer bookings
```

### Reviews
```
GET    /api/reviews/                - List reviews
POST   /api/reviews/                - Create review
```

---

## 🚢 Deployment

### Backend (Render)
1. Create account on [Render](https://render.com)
2. Create new Web Service
3. Connect GitHub repository
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `gunicorn smartbiz_backend.wsgi:application`
6. Add environment variables

### Frontend (Vercel)
1. Create account on [Vercel](https://vercel.com)
2. Import GitHub repository
3. Set framework preset: Next.js
4. Add environment variable: `NEXT_PUBLIC_API_URL`
5. Deploy!

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- Email: your.email@example.com

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Designed as a capstone project
- Built with modern web technologies
- Inspired by platforms like UrbanClap and Shopify

---

## 📝 Future Enhancements

- [ ] Real-time notifications
- [ ] Payment gateway integration (Stripe/PayPal)
- [ ] Email notifications (SendGrid)
- [ ] SMS notifications (Twilio)
- [ ] Advanced search with Elasticsearch
- [ ] Mobile app (React Native)
- [ ] Multi-language support
- [ ] Dark mode

---

**⭐ If you like this project, please give it a star on GitHub!**