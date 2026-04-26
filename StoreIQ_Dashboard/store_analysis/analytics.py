import pandas as pd
import numpy as np
import json

def load_data(filepath='data/superstore.csv'):
    df = pd.read_csv(filepath, parse_dates=['Order Date', 'Ship Date'])
    return df

def get_kpis(df):
    return {
        'total_sales': round(df['Sales'].sum() * df['Quantity'].sum() / df['Quantity'].sum(), 2),
        'total_profit': round(df['Profit'].sum(), 2),
        'total_orders': df['Order ID'].nunique(),
        'total_customers': df['Customer ID'].nunique(),
        'avg_order_value': round((df['Sales'] * df['Quantity']).sum() / df['Order ID'].nunique(), 2),
        'profit_margin': round((df['Profit'].sum() / (df['Sales'] * df['Quantity']).sum()) * 100, 2),
        'total_quantity': int(df['Quantity'].sum()),
        'avg_discount': round(df['Discount'].mean() * 100, 2)
    }

def sales_over_time(df):
    df['Month'] = df['Order Date'].dt.to_period('M')
    monthly = df.groupby('Month').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique')
    ).reset_index()
    monthly['Month'] = monthly['Month'].astype(str)
    return monthly.to_dict(orient='records')

def category_performance(df):
    cat = df.groupby('Category').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique'),
        Quantity=('Quantity', 'sum')
    ).reset_index()
    cat['Margin'] = round(cat['Profit'] / cat['Sales'] * 100, 2)
    return cat.to_dict(orient='records')

def subcategory_performance(df):
    sub = df.groupby(['Category', 'Sub-Category']).agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Quantity=('Quantity', 'sum')
    ).reset_index()
    sub = sub.sort_values('Sales', ascending=False)
    return sub.to_dict(orient='records')

def region_performance(df):
    reg = df.groupby('Region').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique'),
        Customers=('Customer ID', 'nunique')
    ).reset_index()
    reg['Margin'] = round(reg['Profit'] / reg['Sales'] * 100, 2)
    return reg.to_dict(orient='records')

def segment_performance(df):
    seg = df.groupby('Segment').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique')
    ).reset_index()
    seg['Margin'] = round(seg['Profit'] / seg['Sales'] * 100, 2)
    return seg.to_dict(orient='records')

def top_products(df, n=10):
    prod = df.groupby('Product Name').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Quantity=('Quantity', 'sum')
    ).reset_index()
    top = prod.nlargest(n, 'Sales')
    return top.to_dict(orient='records')

def discount_impact(df):
    df['Discount_Bucket'] = pd.cut(df['Discount'],
        bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5],
        labels=['No Discount', '1-10%', '11-20%', '21-30%', '31-50%'])
    disc = df.groupby('Discount_Bucket', observed=True).agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique')
    ).reset_index()
    disc['Margin'] = round(disc['Profit'] / disc['Sales'] * 100, 2)
    return disc.to_dict(orient='records')

def yearly_comparison(df):
    df['Year'] = df['Order Date'].dt.year
    yearly = df.groupby('Year').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique')
    ).reset_index()
    return yearly.to_dict(orient='records')

def ship_mode_analysis(df):
    ship = df.groupby('Ship Mode').agg(
        Orders=('Order ID', 'nunique'),
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2))
    ).reset_index()
    return ship.to_dict(orient='records')

def state_performance(df):
    state = df.groupby('State').agg(
        Sales=('Sales', lambda x: round((x * df.loc[x.index, 'Quantity']).sum(), 2)),
        Profit=('Profit', lambda x: round(x.sum(), 2)),
        Orders=('Order ID', 'nunique')
    ).reset_index()
    state = state.sort_values('Sales', ascending=False).head(15)
    return state.to_dict(orient='records')

def get_all_analytics(filepath='data/superstore.csv'):
    df = load_data(filepath)
    return {
        'kpis': get_kpis(df),
        'sales_over_time': sales_over_time(df),
        'category_performance': category_performance(df),
        'subcategory_performance': subcategory_performance(df),
        'region_performance': region_performance(df),
        'segment_performance': segment_performance(df),
        'top_products': top_products(df),
        'discount_impact': discount_impact(df),
        'yearly_comparison': yearly_comparison(df),
        'ship_mode_analysis': ship_mode_analysis(df),
        'state_performance': state_performance(df)
    }

if __name__ == '__main__':
    data = get_all_analytics()
    print("KPIs:", json.dumps(data['kpis'], indent=2))
    print("Categories:", json.dumps(data['category_performance'], indent=2))
