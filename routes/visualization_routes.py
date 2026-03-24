import matplotlib
matplotlib.use('Agg')   # 🔥 FIX

from flask import Blueprint, jsonify
import pandas as pd
import matplotlib.pyplot as plt
import os

from preprocessing.preprocess import preprocess_data

viz_bp = Blueprint('viz', __name__, url_prefix="/api")

@viz_bp.route('/visualize', methods=['GET'])
def visualize():

    df = pd.read_csv("data.csv")
    df = preprocess_data(df)

    os.makedirs("static", exist_ok=True)

    plt.figure()
    df['Accuracy'].hist()
    plt.savefig("static/accuracy.png")
    plt.close()

    return jsonify({
        "message": "Visualization created",
        "file": "/static/accuracy.png"
    })