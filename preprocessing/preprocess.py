import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from scipy.stats import zscore

def preprocess_data(df):

    df = df.dropna().drop_duplicates()

    # Feature Engineering
    df['activity_intensity'] = (
        df['Fire_Rate'] +
        df['Movement_Speed'] +
        df['Aim_Smoothness']
    ) / 3

    df['abnormal_score'] = (
        abs(zscore(df['Reaction_Time'])) +
        abs(zscore(df['Accuracy'])) +
        abs(zscore(df['KDR']))
    ) / 3

    df['gameplay_pattern'] = (
        df['Accuracy'] * 0.4 +
        df['Headshot_Ratio'] * 0.3 +
        df['Aim_Smoothness'] * 0.3
    )

    # Scaling
    scaler = MinMaxScaler()
    cols = [
        'Reaction_Time','Accuracy','Headshot_Ratio',
        'Fire_Rate','Movement_Speed','Aim_Smoothness',
        'KDR','activity_intensity','abnormal_score','gameplay_pattern'
    ]

    df[cols] = scaler.fit_transform(df[cols])

    return df