# 🚗 AI Car Price Predictor

An AI-powered web application that predicts the price of used cars based on key features such as brand, mileage, engine capacity, power, and more. Built with a clean and interactive Streamlit interface, this project demonstrates practical machine learning deployment.

---

## 🚀 Features

* 🔹 Interactive and user-friendly UI using Streamlit
* 🔹 Real-time car price prediction
* 🔹 Supports multiple input parameters (brand, fuel type, mileage, engine, etc.)
* 🔹 Machine learning model integration
* 🔹 Clean and responsive design

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Pandas**
* **Scikit-learn**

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
│── README.md                   # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```
git clone https://github.com/hitesh1178/ai-car-price-predictor.git
cd ai-car-price-predictor
```

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Run the Application

```
streamlit run app.py
```

### 4️⃣ Open in Browser

```
http://localhost:8501
```

---

## 📊 How It Works

1. User inputs car details (brand, year, mileage, etc.)
2. Data is preprocessed and scaled
3. Machine learning model predicts the price
4. Result is displayed instantly in the UI

---

## 📌 Requirements

```
streamlit
pandas
scikit-learn
```

---

## ⚠️ Notes

* Ensure all `.pkl` files and dataset are present in the same directory as `app.py`
* If deployment fails, check dependencies and file paths

---

## 🌐 Future Improvements

* Add more advanced ML models
* Improve UI/UX with animations
* Add model explainability (feature importance)
* Deploy with cloud scalability

---

## 👨‍💻 Author

**Hitesh Prajapati**
GitHub: https://github.com/hitesh1178

---

## 📄 License

This project is licensed under the MIT License.
