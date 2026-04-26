from flask import Flask, render_template, jsonify, request
import pandas as pd
import os
from analytics import get_all_analytics, load_data
import json

app = Flask(__name__)

DATA_PATH = 'data/superstore.csv'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/analytics')
def analytics():
    try:
        data = get_all_analytics(DATA_PATH)
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/filter')
def filter_data():
    try:
        df = load_data(DATA_PATH)
        year = request.args.get('year', 'all')
        region = request.args.get('region', 'all')
        category = request.args.get('category', 'all')
        
        if year != 'all':
            df = df[df['Order Date'].dt.year == int(year)]
        if region != 'all':
            df = df[df['Region'] == region]
        if category != 'all':
            df = df[df['Category'] == category]
        
        from analytics import (get_kpis, sales_over_time, category_performance,
                               region_performance, segment_performance, subcategory_performance,
                               discount_impact, state_performance)
        
        data = {
            'kpis': get_kpis(df),
            'sales_over_time': sales_over_time(df),
            'category_performance': category_performance(df),
            'subcategory_performance': subcategory_performance(df),
            'region_performance': region_performance(df),
            'segment_performance': segment_performance(df),
            'discount_impact': discount_impact(df),
            'state_performance': state_performance(df)
        }
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/upload', methods=['POST'])
def upload():
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file'}), 400
        file = request.files['file']
        if file.filename.endswith('.csv'):
            file.save(DATA_PATH)
        elif file.filename.endswith('.xlsx'):
            df = pd.read_excel(file)
            df.to_csv(DATA_PATH, index=False)
        return jsonify({'success': True, 'message': 'File uploaded successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
