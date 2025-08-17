
# 🚗 Car Price Predictor - Machine Learning Web App

A professional Machine Learning project that predicts the **estimated selling price** of a car (new, second-hand, or third-hand) based on user input. The model is trained on a real-world dataset (CarDekho: 2000–2025) and deployed using **Streamlit** for a modern, interactive user experience.

---

## 📌 What is This Project?

This project is a **Car Price Prediction System** built using:
- 🧠 **Machine Learning (Random Forest Regressor)** for accurate price prediction
- 🌐 **Streamlit** to create a professional, browser-based user interface
- 📊 A cleaned and engineered **real-world dataset** from CarDekho (2000–2025)
- 🛠️ Modular structure with easy deployment on GitHub and Streamlit Cloud

---

## ⚙️ How Does It Work?

1. **User enters car features** via Streamlit GUI (brand, model, km driven, age, engine, etc.)
2. Data is preprocessed using pipelines (imputation, encoding)
3. ML model predicts the car price instantly
4. Output is shown in a professional interface with one click

---

## 🧾 Input Features

| Feature              | Description                              |
|----------------------|------------------------------------------|
| `brand`              | Car brand (e.g., Hyundai, Toyota)        |
| `model`              | Specific car model name                  |
| `vehicle_age`        | Age of the car in years                  |
| `km_driven`          | Total kilometers driven                  |
| `seller_type`        | Type of seller (Individual, Dealer)      |
| `fuel_type`          | Petrol, Diesel, CNG, LPG, Electric       |
| `transmission_type`  | Manual or Automatic                      |
| `mileage`            | Mileage in km/l                          |
| `engine`             | Engine displacement in CC                |
| `max_power`          | Maximum power in BHP                     |
| `seats`              | Number of seats                          |

The target output is: **Predicted Selling Price in ₹**

---

## 🛠 Project Structure

```
car_price_predictor/
├── app.py                 # Streamlit frontend
├── train_model.py         # Model training script
├── cardekho_dataset.csv   # Real-world car dataset
├── model/
│   └── car_price_model.pkl  # Saved ML model
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 🧠 ML Model Details

- **Algorithm**: RandomForestRegressor
- **Preprocessing**:
  - Imputation for missing values
  - One-hot encoding for categorical columns
- **Evaluation Metrics**:
  - R² Score (Train & Test)
  - Overall average R² accuracy

---

## 💻 Local Setup Instructions

### 1. Clone the Repository

```
git clone https://github.com/your-username/car_price_predictor.git
cd car_price_predictor
```

### 2. Create Virtual Environment (optional but recommended)

```
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 3. Install Required Packages

```
pip install -r requirements.txt
```

### 4. Train the ML Model (if not already trained)

```
python train_model.py
```

### 5. Launch the Streamlit App

```
streamlit run app.py
```

---

## ☁️ Deploy on GitHub & Streamlit Cloud

### 🔁 Upload to GitHub

1. Create a new GitHub repo (e.g., `car_price_predictor`)
2. Push your code:

```
git init
git remote add origin https://github.com/your-username/car_price_predictor.git
git add .
git commit -m "Initial commit"
git push -u origin main
```

### 🚀 Deploy to Streamlit Cloud

1. Go to: https://streamlit.io/cloud
2. Click **New App**
3. Select your GitHub repo and `app.py` file
4. Click **Deploy**

Your app is now live 🎉

---

## 📬 Author

**Jagathratchagan V.E**  
GitHub: [your-username](https://github.com/your-username)

---

## 📢 License

This project is for educational/demo purposes. You can modify and use it for your own learning or deployment.
