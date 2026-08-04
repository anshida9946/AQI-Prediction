# 🌍 Air Quality Index (AQI) Prediction

## 📌 Project Overview
This project predicts the **Air Quality Index (AQI)** using machine learning techniques. The model is trained on the **city_day.csv** dataset, which contains various air pollutant concentrations collected from different cities.

The project demonstrates the complete machine learning workflow, including:
- Data Loading
- Data Cleaning
- Data Preprocessing
- Feature Selection
- Model Training
- Model Evaluation
- AQI Prediction
- Data Visualization

---

## 📂 Dataset

**Dataset:** `city_day.csv`

### Features Used
- PM2.5
- PM10
- NO
- NO2
- NOx
- NH3
- CO
- SO2
- O3
- Benzene
- Toluene
- Xylene

### Target Variable
- AQI (Air Quality Index)

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

---

## 📦 Required Libraries

Install the required libraries using:

```bash
pip install pandas numpy matplotlib scikit-learn
```

---

## 🚀 Project Workflow

### Step 1: Import Libraries

Import all necessary Python libraries.

### Step 2: Load Dataset

Read the dataset using Pandas.

### Step 3: Data Preprocessing

- Remove unnecessary columns.
- Handle missing values.
- Select input features and target variable.

### Step 4: Split Dataset

Split the dataset into:
- Training Set (80%)
- Testing Set (20%)

### Step 5: Train the Model

Train a **Linear Regression** model using the training data.

### Step 6: Predict AQI

Use the trained model to predict AQI values for the testing data.

### Step 7: Evaluate the Model

Evaluate the model using:
- R² Score
- Mean Squared Error (MSE)

### Step 8: Visualize Results

Visualize:
- Actual vs Predicted AQI
- AQI Distribution

---

## 📁 Project Structure

```
AQI-Prediction/
│
├── city_day.csv
├── AQI_Prediction.ipynb
├── README.md
└── requirements.txt
```

---

## 📊 Machine Learning Model

**Algorithm Used**

- Linear Regression

The model learns the relationship between air pollutant concentrations and the Air Quality Index (AQI).

---

## 📈 Evaluation Metrics

The model performance is evaluated using:

- R² Score
- Mean Squared Error (MSE)

Example:

```
R² Score : 0.91
Mean Squared Error : 285.43
```

*(Values may vary depending on preprocessing and train-test split.)*

---

## 🎯 Future Improvements

- Random Forest Regressor
- Decision Tree Regressor
- XGBoost Regressor
- Gradient Boosting
- Hyperparameter Tuning
- Cross Validation
- Feature Engineering
- Real-time AQI Prediction

---

## 📷 Output

The project generates:

- AQI Predictions
- Actual vs Predicted Scatter Plot
- AQI Distribution Histogram
- Model Performance Metrics

---

## 🌱 Applications

- Environmental Monitoring
- Smart City Solutions
- Pollution Forecasting
- Public Health Analysis
- Government Decision Support Systems

---

## 👨‍💻 Author

**Name:** Anshida

Project: **Air Quality Index Prediction using Machine Learning**

---

## 📜 License

This project is created for educational and learning purposes.