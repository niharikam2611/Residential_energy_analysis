import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.linear_selection import train_test_split # type: ignore
import joblib
from analytics import load_energy_data # type: ignore
def prepare_data(df):
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.dayofweek
    X = df[['hour','day','is weekend','ac_usage','fridge_usage','washing_usage','lights_usage']]
    y = df['total_usage']
    return train_test_split(X,y,test_size=0.2,random_state=42)