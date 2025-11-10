import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Step 1: Download historical data using yfinance
def get_stock_data(ticker, start_date, end_date):
    stock_data = yf.download(ticker, start=start_date, end=end_date, auto_adjust=True)

    return stock_data

# Step 2: Preprocessing data (e.g., using 'Close' price)
def preprocess_data(data):
    # Create a new column for future prediction (shift 'Close' column by 1 day)
    data['Future'] = data['Close'].shift(-1)
    
    # Drop the last row as it will have NaN for 'Future'
    data = data.dropna()

    return data

# Step 3: Feature engineering (Optional)
def feature_engineering(data):
    # Example: Adding a moving average as a feature
    data['MA20'] = data['Close'].rolling(window=20).mean()
    
    # Drop rows with NaN (due to rolling mean)
    data = data.dropna()
    
    return data

# Step 4: Prepare data for training/testing
def prepare_data(data):
    X = data[['Close', 'MA20']]  # Features: 'Close' and 'MA20'
    y = data['Future']  # Target: Next day's 'Close'
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
    
    return X_train, X_test, y_train, y_test

# Step 5: Build the Linear Regression model
def build_model(X_train, y_train):
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    return model

# Step 6: Evaluate the model
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    print(f"RMSE: {rmse}")
    print(f"R-squared: {r2}")
    
    return y_pred

# Step 7: Plot the results
def plot_results(y_test, y_pred):
    plt.figure(figsize=(10, 5))
    plt.plot(y_test.index, y_test, label='Actual', color='blue')
    plt.plot(y_test.index, y_pred, label='Predicted', color='red')
    plt.title('Stock Price Prediction')
    plt.legend()
    plt.show()

# Main function to run the model
def main():
    # Example: Predicting stock price for 'AAPL' (Apple Inc.)
    ticker = 'AAPL'
    start_date = '2020-01-01'
    end_date = '2023-01-01'

    # Get data
    stock_data = get_stock_data(ticker, start_date, end_date)
    
    # Preprocess and feature engineering
    stock_data = preprocess_data(stock_data)
    stock_data = feature_engineering(stock_data)

    # Prepare data for training/testing
    X_train, X_test, y_train, y_test = prepare_data(stock_data)

    # Build and evaluate the model
    model = build_model(X_train, y_train)
    y_pred = evaluate_model(model, X_test, y_test)

    # Plot results
    plot_results(y_test, y_pred)

if __name__ == "__main__":
    main()
