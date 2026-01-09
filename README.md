# 🛡️ AI-Based Job Scam Detection System

An AI-powered web application that detects fraudulent job postings using **Machine Learning, NLP, and OCR**.  
The system analyzes job descriptions or job poster images and predicts whether a job is **Legit**, **Possibly Scam**, or **Scam**.

---

## 🚀 Features

- 🔍 Detects scam job postings using Machine Learning
- 📝 Supports **text-based job descriptions**
- 🖼️ Supports **image-based job posters/screenshots** using OCR
- 📊 Displays scam probability score
- 🌐 Simple and user-friendly Flask web interface
- ❌ No database required (real-time prediction)

---

## 🧠 System Workflow

1. User inputs job description **or uploads an image**
2. Image input is processed using **OCR (Tesseract)**
3. Extracted text is cleaned using **NLP techniques**
4. Text is converted to numerical features using **TF-IDF**
5. A trained **Logistic Regression model** predicts scam probability
6. Result is displayed to the user

---

## 🧰 Tech Stack

- **Python**
- **Machine Learning**
- **Natural Language Processing (NLP)**
- **Logistic Regression**
- **Flask**
- **Tesseract OCR**
- **HTML, CSS**

## 📂 Project Structure

Job_Scam_Detection/
│
├── app.py
├── train_model.py
├── requirements.txt
│
├── model/
│ ├── scam_model.pkl
│ └── tfidf.pkl
│
├── templates/
│ ├── index.html
│ └── result.html
│
├── static/
│ └── style.css
│
└── dataset/
└── fake_job_postings.csv



## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

    pip install -r requirements.txt
    
### 2️⃣ Train the Model

     python train_model.py

### 3️⃣ Run the Flask App

     python app.py

## 🧪 Sample Scam Indicators

- Urgent hiring

- No interview process

- Work from home promises

- Registration or processing fee

- Limited slots available

## 📊 Dataset

- Fake Job Postings Dataset from Kaggle

- Used for supervised machine learning training

## 🎯 Use Cases

- Job seekers verifying job authenticity

- Students learning ML + NLP + Flask integration

- Demonstration of OCR + ML pipeline

## 📸 Screenshots

### Text Input 1
![Home Page](static/texttest1.png)

### 📝 Prediction
![Text Input Result](static/texttextop2.png)

### Text Input 2
![Home Page](static/texttest2.png)

### 📝 Prediction
![Text Input Result](static/texttestop1.png)

### 🖼️ Image Input
![Image Input Result](static/imgtest.png)

### 📝 Prediction
![Image Input Result](static/imgtestop.png)
