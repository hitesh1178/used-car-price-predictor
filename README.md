# 🚗 AI Car Price Predictor

An AI-powered web application that predicts used car prices based on key features such as brand, mileage, engine capacity, power, and more. Built using Streamlit and deployed online for real-time interaction.

---

## 🌐 Live Demo

👉 https://car-price-predictor-hitesh.streamlit.app/

---

## 🚀 Features

* Interactive and clean UI built with Streamlit
* Real-time car price prediction
* Supports multiple input parameters (brand, fuel type, mileage, engine, etc.)
* Machine learning model integration
* Fast and responsive user experience

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* Scikit-learn

---

## 📂 Project Structure

```
ai-car-price-predictor/
│── app.py                      # Main Streamlit application
│── model.pkl                   # Trained ML model
│── scaler.pkl                  # Data scaler
│── columns.pkl                 # Feature columns
│── Car Dataset Processed.csv   # Dataset
│── requirements.txt            # Dependencies
│── README.md                   # Documentation
```

---

## ⚙️ Installation & Setup (Local)

### 1. Clone the repository

```
git clone https://github.com/hitesh1178/used-car-price-predictor.git
cd used-car-price-predictor
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
streamlit run app.py
```

### 4. Open in browser

```
http://localhost:8501
```

---

## 📊 How It Works

1. User inputs car details (brand, year, mileage, etc.)
2. Data is preprocessed and scaled
3. Machine learning model predicts the price
4. Result is displayed instantly

---

## ⚠️ Notes

* Ensure all `.pkl` files and dataset are present in the same directory as `app.py`
* If running locally, make sure required libraries are installed

---

## 🌱 Future Improvements

* Add more advanced ML models
* Improve UI/UX with animations
* Add model explainability (feature importance)
* Enhance dataset for better accuracy

---

## 👨‍💻 Author

**Hitesh Prajapati**
GitHub: https://github.com/hitesh1178

---

## 📄 License

This project is licensed under the MIT License.
