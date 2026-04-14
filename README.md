# Diabetes Prediction System

A web-based application that predicts whether a person is likely to have diabetes based on medical input parameters.
Built using Machine Learning with Flask, HTML, CSS, and JavaScript.

---

## Features

* User Authentication (Login & Register)
* Diabetes Prediction using Machine Learning
* Input-based prediction system
* Clean and user-friendly interface
* Separate Field Information page
* Responsive design

---

## Machine Learning Model

* Algorithm: Logistic Regression
* Library: scikit-learn
* Dataset: PIMA Indians Diabetes Dataset

The model predicts:

* 0 → No Diabetes
* 1 → Diabetes Detected

---

## Input Parameters

* Pregnancies
* Glucose
* Blood Pressure
* Skin Thickness
* Insulin
* BMI
* Diabetes Pedigree Function
* Age

---

## Technologies Used

* Python (Flask)
* HTML, CSS, JavaScript
* SQLite (Database)
* scikit-learn
* pandas
* numpy

---

## Project Structure

```
Diabetes_Prediction_System/
│
├── app.py
├── model.pkl
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── info.html
│
├── static/
│   ├── style.css
│   └── script.js
```

---

## Installation & Setup

1. Clone the repository:

```
git clone https://github.com/team5-projects/Diabetes_Prediction_System.git
```

2. Navigate to project folder:

```
cd Diabetes_Prediction_System
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the application:

```
python app.py
```

5. Open in browser:

```
http://127.0.0.1:5000/
```

---

## Database Setup

* The application uses SQLite database (users.db)
* The database is automatically created when the application runs for the first time
* A users table is created to store login credentials

---

## Login System

* Users can register and login
* Session-based authentication is used

---

## Team Members

* S. M. M. Siva Priya
* M. Lalitha Sowjanya
* N. Surya Manikanta
* A. S. R. S. Surya Teja