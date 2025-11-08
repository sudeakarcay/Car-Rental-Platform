# 🚗 Car Rental Platform

## 🌟 Features

### 🔐 User Authentication & Authorization  
- Secure **JWT-based** authentication (login, register, token validation).  
- Each user has **personalized access** for secure operations.  

### 🚘 Car Management System  
- Merchants can **add**, **update**, and **delete** cars.   

### 🏁 Car Rental Process  
- Users can **browse available cars** and start a rental process.  
- Rented cars are automatically **linked to the user**.  
- The system updates the car status to **“rented”**.  

### 🔄 Return System  
- Users can **return their rented cars**.  
- The car status changes automatically to **“available”**.  

## 🧱 Backend & Database Architecture  

- Developed with **Flask RESTx Framework** using a **modular REST API** structure.  
- Namespaced controllers for maintainable code organization:  
  - `user_controller`  
  - `car_controller`  
  - `rental_controller`  
- **PostgreSQL** used for relational data management.  
- **SQLAlchemy ORM** manages models and their relationships (`users`, `cars`, `rentals`).  
- **Docker Compose** ensures isolated and portable services (Flask API + PostgreSQL).  

---

## 🔐 Security  

- **JWT authentication** required for every API request.  
- **flask_bcrypt** used for secure password hashing and storage.  
- **@jwt_required()** decorator enforces authorization across protected endpoints.  

---

## ⚙️ Infrastructure & Configuration  

- Configurable environment variables via `config.py`:  
  - `DB_URL`  
  - `JWT_SECRET_KEY`  
- `docker-compose.yml` enables one-command setup of all services. 
