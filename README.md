# Bitcoin Price Prediction Using Multiple ML Models

##  Project Overview
This project forecasts Bitcoin closing price using diverse models:
- **Time Series Model**: ARIMA  
- **Regression Models**:
  - Linear Regression
  - Decision Tree Regressor
  - Random Forest Regressor
  - Gradient Boosting Regressor
  - Support Vector Regressor (SVR)

I applied `MinMaxScaler` and `train_test_split` for preprocessing and used `GridSearchCV` to tune hyperparameters for minimal Mean Absolute Error (MAE). Final evaluation compares predicted vs actual close prices.

---

##  Table of Contents
1. [Dataset](#dataset)
2. [Data Preprocessing](#data-preprocessing)  
3. [Modeling](#modeling)  
4. [Hyperparameter Tuning](#hyperparameter-tuning)  
5. [Evaluation](#evaluation)  
6. [Results](#results)  

---

## Dataset
- **Source**: Historical Bitcoin data
- **Features**:
  - `Open`, `High`, `Low` (used as input features)  
  - `Close` (target variable)

---

## Data Preprocessing
1. **Loading Data**: Read into a DataFrame (e.g., `.csv`)  
2. **Features & Target**:
   ```python
   X = df[['Open', 'High', 'Low']]
   y = df['Close']
3. **Train-test split**:
   from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
4. **Normalization**:
   from sklearn.preprocessing import MinMaxScaler
        scaler = MinMaxScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)


---


## Modeling
 
**Model definitions**:
    
    1. ARIMA — a classical time-series model known for effective short-term forecasting in Bitcoin price trends 

    2. Linear Regression — captures linear dependencies between input features and the target.
    
    3. Decision Tree Regressor — interpretable model splitting data via hierarchy of feature thresholds.
    
    4. Random Forest Regressor — an ensemble of decision trees; robust against overfitting and often effective for time-series forecasting tasks 
    
    5. Gradient Boosting Regressor — builds models sequentially to minimize residual errors; frequently outperforms even Random Forests 
    
    6. Support Vector Regressor (SVR) — flexible regression framework, effective in prior crypto forecasting use cases 
    
---    
    

## Evaluation

1. After training with optimal parameters, predictions were made and assessed:
           y_pred = best_model.predict(X_test)


2. **Evaluation Metric**:
   Mean Absolute Error (MAE) as the primary measure.
   (Optionally) RMSE, R², or MAPE.

3. **Comparison**: Create a DataFrame to compare actual vs. predicted values:
   comparison = pd.DataFrame({'Actual': y_test, 'Predicted': y_pred})
   print(comparison.head())

4.**Visualization**: Plotting Actual vs Predicted close prices over time for intuitive insight.   

---

## Result
1. **ARIMA**:
    MAE: 14.89
2. **Linear Regression**:
    MAE: 8.48
3. **Decision Tree Regressor**:
    MAE: 47.37
4. **Random Forest Regressor**:
    MAE: 57.90
5. **Gradient Boosting Regressor**:
    MAE: 47.92
6. **Support Vector Regressoor**:
    MAE: 13.31      