import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def load_energy_data(filepath="data/energy_data.csv"):
    df = pd.read_csv(filepath, parse_dates=['timestamp'])
    return df

def visualize_daily_usage(df):
    df['date'] = df['timestamp'].dt.date
    daily_usage = df.groupby('date')['total_usage'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.lineplot(data=daily_usage, x='date', y='total_usage', marker='o', ax=ax)
    ax.set_title('Daily Energy Usage')
    ax.set_xlabel('Date')
    ax.set_ylabel('Total Usage (kWh)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig
    
def usage_by_appliance(df):
    avg_usage = df[['ac_usage', 'fridge_usage', 'washing_machine_usage', 'lights_usage']].mean()
    fig,ax=plt.subplots(figsize=(6,6))
    plt.pie(avg_usage, labels=avg_usage.index, autopct='%1.1f%%', startangle=90)
    ax.set_title('Average Energy Usage by Appliance')
    ax.axis('equal')
    return fig

def hourly_base_usage(df):
    df['hour'] = df['timestamp'].dt.hour
    hourly_usage = df.groupby('hour')['total_usage'].mean().reset_index()
    fig,ax=plt.subplots(figsize=(12, 6))
    sns.barplot(data=hourly_usage, x='hour', y='total_usage')
    ax.set_title('Average Hourly Energy Usage')
    ax.set_label('Hour of Day')
    ax.set_ylabel('Average Usage (kWh)')
    plt.xticks(rotation=0)
    plt.tight_layout()
    return fig