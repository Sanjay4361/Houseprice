import streamlit as st
import pandas as pd 
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv(r'housing_price_dataset.csv')

df['Neighborhood'] = df['Neighborhood'].map({'Rural': 0, 'Suburb': 1, 'Urban': 2})

df['Price'] = np.abs(df['Price'])

#Separeate the input and ouput
x = df.drop(columns=['Price'])
y = df['Price']
lr = LinearRegression()
lr.fit(x,y)

st.title('House Price Predicition')
sqft = st.number_input(label='Enter SQFT of House')
bed = st.number_input(label='Enter no of Bed rooms')
bath = st.number_input(label= 'Enter no of Bath rooms')
neigh = st.number_input(label= 'Enter Neighbourhood(0:Rural,1:Semiurn,2:Urbs')
year = st.number_input(label= 'Enter year of built')
result = lr.predict([[sqft,bed,bath,neigh,year]])[0]

if st.button('Predict'):
    st.write(result) 
       