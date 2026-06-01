## ABSTRACT:

The Doctor Appointment Booking System is a web-based application developed to simplify the process of booking medical appointments. In traditional hospital systems, patients often have to visit the hospital physically or wait in long queues to get an appointment with a doctor. This process is time-consuming and inconvenient for patients.
The main objective of this system is to provide an easy and efficient way for patients to book doctor appointments online. In this system, users can register and log in to the website, search diseases, and find suitable specialist doctors. After selecting a doctor, the patient can book an appointment easily through the system.
Doctors can login to the system and view the appointments booked by patients. The administrator manages the entire system by adding doctors, diseases, and monitoring appointments.
The system is developed using HTML, CSS, and JavaScript for the frontend, Python Flask for the backend, and MySQL for the database.
This system helps reduce waiting time in hospitals, improves appointment management, and provides a convenient platform for communication between patients and doctors.

## Technologies Used:

* Python (Flask)
* MySQL
* HTML
* CSS
* JavaScript

## Program Implementation:

The Doctor Appointment Booking System includes the following modules:

* User Module – Registration, login, searching doctors, booking appointments
* Disease Identification Module – Finding specialist doctors based on diseases and symptoms
* Doctor Module – Viewing and managing appointments
* Appointment Module – Booking and tracking appointments
* Admin Module – Managing doctors, diseases, users, and appointments

The system stores all data in the MySQL database and provides a simple and user-friendly interface.

## Project Structure:

### Main File :
* `app.py`

### Admin Pages :
* `adminlogin.html`
* `admindashboard.html`
* `adddisease.html`
* `adddoctors.html`
* `showdisease.html`
* `showdoctors.html`
* `edit.html`
* `editdisease.html`
* `editdoctor.html`
* `viewappointments.html`
* `viewusers.html`

### Doctor Pages:
* `doctorhome.html`
* `doctorlogin.html`
* `doctordashboard.html`

### User Pages :
* `base.html`
* `login.html`
* `register.html`
* `disease.html`
* `book.html`
* `myappointments.html`
* `success.html`

### CSS Files :
* `loginstyle.css`
* `doctorstyle.css`
* `adminstyle.css`

### JavaScript :
* `script.js`

## Features :

* User Registration and Login
* Doctor Login and Dashboard
* Admin Login and Dashboard
* Disease-Based Doctor Search
* Doctor Availability Checking
* Online Appointment Booking
* Appointment Status Tracking
* Doctor Appointment Management
* User Management
* Disease Management
* Doctor Management
* Appointment Management
* Secure Database Storage
* User-Friendly Interface

## Screen Layout / Run Project

### Run the project using:

python app.py

### Then open the application in your browser:

http://127.0.0.1:5000

## Screen Layout :

### 1.Register page
Users can create a new account by entering their details. After registration, they can log in to the system.
<img width="978" height="511" alt="image" src="https://github.com/user-attachments/assets/f0d40b7a-6f4f-4ae8-a1e7-f2c72833297e" />
<img width="978" height="532" alt="image" src="https://github.com/user-attachments/assets/69fbb215-d0f3-494b-92e3-942fe013c5c8" />

### 2.Login page
This page allows users to log in to the system by entering their email and password.
<img width="940" height="598" alt="image" src="https://github.com/user-attachments/assets/98379c08-edbe-4d74-b8ad-af100d6d59c4" />
 
### 3.Find Your Disease Page
This page shows diseases, symptoms, and the specialist doctor for each disease.
<img width="960" height="498" alt="image" src="https://github.com/user-attachments/assets/d0494503-f8b3-42dc-b9d6-7190c3ed74e1" />
<img width="940" height="563" alt="image" src="https://github.com/user-attachments/assets/b3927eed-72b2-4542-ad55-da8cc328175e" />
 
### 4.Find Your Doctor Page
This page displays the list of doctors with their specialization and experience.
Users can select a doctor and click Book Appointment to schedule a consultation.
<img width="940" height="529" alt="image" src="https://github.com/user-attachments/assets/0f7ea407-6aa6-4c9a-ba40-f19e7e210298" />
 
### 5.Book Appointment Page
This page allows the user to select a date and time to book an appointment with the doctor.
If the same user tries to book the same time slot again, the system shows “You already booked this slot.”
If another user tries to book the same doctor at the same time, the system shows “Doctor is not available at this time.”
<img width="940" height="408" alt="image" src="https://github.com/user-attachments/assets/9d882313-367e-46d1-8c1f-eb7020201338" />

### 6.Appointment Confirmation Page
Appointment Booked!
Your appointment has been booked successfully.
Logout
This option allows the user to securely log out from the system. 
<img width="940" height="394" alt="image" src="https://github.com/user-attachments/assets/3ea40d9f-0417-412a-9f50-c3a5b10529a4" />

### 7.Doctor login page
This page allows doctors to log in by entering their email and password.
If incorrect details are entered, the system displays “Invalid credentials.”
<img width="940" height="489" alt="image" src="https://github.com/user-attachments/assets/9c3bec59-615e-442e-aca4-33a083d9b5bc" />
 
### 8. View Appointments Page
This page allows the doctor to view the list of appointments booked by patients.
Doctors can check patient details, appointment date, and time.
<img width="940" height="450" alt="image" src="https://github.com/user-attachments/assets/8b856a06-7ee4-4cf1-8562-7a3202fdbc8d" />
 
### 9.Doctor Dashboard
This page displays the list of patient appointments for the doctor.
It shows details such as Patient ID, Patient Name, Phone, Date, Time, Queue, Status, and Action.
<img width="940" height="513" alt="image" src="https://github.com/user-attachments/assets/b1984dc2-ea0f-436b-b491-a753ebb1e45a" />
 
### 10.Appointment Tracking Page
This page allows users to track the status of their appointments.
The appointment status changes as Booked → Confirmed → Consultation → Completed based on the doctor's update.
<img width="940" height="497" alt="image" src="https://github.com/user-attachments/assets/bd025dcf-9547-49f3-97bd-bd34459f4359" />
 
### 11.Admin Login Page
This page allows the administrator to log in to the system using the admin credentials.
Only the admin can log in. If other users try to log in, the system displays “Invalid login.
<img width="940" height="492" alt="image" src="https://github.com/user-attachments/assets/1a0661bc-b2bf-4e9c-a498-d1d998559dde" />

### 12.Admin Dashboard
This page allows the admin to manage the system.
The admin can add doctors, add diseases, view doctors, view diseases, view users, and view appointments.
 <img width="940" height="474" alt="image" src="https://github.com/user-attachments/assets/7b454603-0736-435c-a9a7-1d4f7d6aa079" />

### 13. Add Doctor Page
This page allows the admin to add new doctor details to the system.
The admin enters Doctor ID, Doctor Name, Speciality, Experience, and Password and clicks Add Doctor to save the information.
 <img width="940" height="461" alt="image" src="https://github.com/user-attachments/assets/620ecf10-c02d-4379-97af-ba2f7960850a" />

### 14.Add Disease Page
This page allows the admin to add disease details to the system.
The admin enters Disease Name, Symptoms, and Specialist and clicks Add Disease to save the information.
 <img width="940" height="551" alt="image" src="https://github.com/user-attachments/assets/8b60addf-609d-4f63-bbe7-d4ebd0d56e22" />

### 15. Doctor List Page
This page displays the list of doctors added by the admin.
It shows details such as ID, Name, Speciality, Experience, and Password, and the admin can edit or delete doctor details.
<img width="940" height="304" alt="image" src="https://github.com/user-attachments/assets/c924ab03-87bc-413a-9de7-d9913f72d9b8" />
 
### 16. Disease List Page
This page displays the list of diseases added by the admin.
It shows details such as ID, Name, Symptoms, and Specialist, and the admin can edit or delete disease details.
 <img width="940" height="244" alt="image" src="https://github.com/user-attachments/assets/e3bf7312-fc9f-4266-ac5e-6596402e560d" />

### 17. View Users Page
This page displays the list of all registered users in the system.
It shows details such as ID, Name, Email, Password, and Phone.
<img width="939" height="265" alt="image" src="https://github.com/user-attachments/assets/77440485-ca5b-4e24-882f-7eb735b475b0" />
 
### 18.View Appointments Page
This page displays all appointments booked by users in the system.
It shows details such as ID, Patient, Doctor, Date, Time, and Status
 <img width="940" height="221" alt="image" src="https://github.com/user-attachments/assets/1cb586ba-5f58-4ebc-97b8-87e95ddf9150" />

## Conclusion
The Doctor Appointment Booking System is developed to simplify the process of booking medical appointments. This system helps users to easily find doctors, check availability, and book appointments without visiting hospitals physically.
The system provides separate modules for Admin, Doctor, and User, which makes the application efficient and user-friendly. Admin can manage doctors, diseases, and users. Doctors can view and update appointment status. Users can register, login, and book appointments quickly.
Overall, this system reduces time, avoids long waiting queues, and improves healthcare service accessibility.

## Future Enhancements :

### The system can be improved further by adding:

* Online Payment Integration
* Video Consultation Facility
* SMS/Email Notifications
* Mobile Application Support (Android/iOS)
* AI-Based Doctor Recommendation System
* Electronic Medical Record (EMR) Integration















