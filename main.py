# weight = float(input('Enter weight: '))
# height = float(input('Enter height: '))
# BMI = weight/(height**2)
# print('BMI: ', BMI)


import streamlit as st

weight = st.number_input('Enter weight in kg: ')
height = st.number_input('Enter height in m: ')

if st.button('Calculate'):
    BMI = weight/(height**2)
    st.write(BMI)