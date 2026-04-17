# FixItAll – Home Service Booking Platform (Backend)

## 📌 Project Overview
FixItAll is a backend system for a home services booking platform where users can request services like plumbing, electrical work, and cleaning. The platform allows users to book services and track their request status, while admins can manage and update service requests.

This backend was developed using Flask and SQLite, and follows RESTful API design.

---

## 🎯 Objectives
- Allow users to register and log in
- Enable users to book home services
- Provide booking status tracking (Pending, Accepted, Finished)
- Allow admins to manage service requests
- Implement role-based access (User & Admin)

---

## 🛠 Tech Stack
- **Backend Framework:** Flask (Python)
- **Database:** SQLite
- **API Style:** RESTful APIs
- **Data Format:** JSON

---

## ⚙️ Key Backend Features

### 👤 User Features
- User registration
- User login
- Book a service
- View personal booking history

### 🛠 Admin Features
- Admin login
- View all user bookings
- Accept service requests
- Mark work as finished
- Delete service requests

---

## 🗄 Database Design

### Users Table
Stores user login credentials.

### Admins Table
Stores admin login credentials.

### Services Table
Stores available services offered.

### Bookings Table
Stores booking details including:
- User information
- Service requested
- Location details
- Date
- Status (Pending / Accepted / Finished)

---

## 🔄 System Workflow

1. User registers and logs in
2. User submits a service booking request
3. Booking is stored with default status **Pending**
4. Admin logs in and views all bookings
5. Admin updates status to **Accepted** or **Finished**
6. User can check booking status anytime

---

## 🌐 API Highlights

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/user/register | Register new user |
| POST | /api/user/login | User login |
| GET | /api/services | Get list of services |
| POST | /api/bookings | Create new booking |
| GET | /api/user/bookings/<id> | Get user's bookings |
| POST | /api/admin/login | Admin login |
| GET | /api/admin/bookings | View all bookings |
| PUT | /api/bookings/<id>/accept | Accept booking |
| PUT | /api/bookings/<id>/finish | Mark booking finished |
| DELETE | /api/bookings/<id> | Delete booking |

---

## 🧠 Learning Outcomes
Through this project, I gained hands-on experience in:
- Building REST APIs using Flask
- Handling HTTP requests and responses
- Database connectivity using SQLite
- Implementing CRUD operations
- Designing backend architecture for role-based systems

---

## 🚀 Future Improvements
- Password hashing for better security
- JWT-based authentication
- Deployment to cloud platform
- Real-time booking updates
