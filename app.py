import streamlit as st
import pandas as pd
import numpy as np
import pickle

FEATURES = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']

# Mean and standard deviation of each feature in the training data (the Pima
# Indians Diabetes dataset, after the notebook replaced zero Glucose,
# BloodPressure, SkinThickness, Insulin and BMI values with medians).
# The model was trained on data scaled with these exact values, so every
# input must be scaled the same way. They match the notebook's X.describe().
TRAIN_MEAN = np.array([3.845052, 121.677083, 72.389323, 29.089844,
                       141.753906, 32.434635, 0.471876, 33.240885])
TRAIN_STD = np.array([3.367384, 30.444321, 12.098155, 8.885030,
                      89.042819, 6.876017, 0.331113, 11.752573])

# In training, a 0 in these columns meant "missing". Treat a 0 input the
# same way by using the training average for that column.
ZERO_MEANS_MISSING = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']


@st.cache_resource
def load_model():
    with open('svm_model.pkl', 'rb') as f:
        return pickle.load(f)


pickled_model = load_model()
st.title('Diabetes Detection System')
st.markdown (
    """
    <style>
    [data-testid='stSidebar'][aria-expanded='true'] > div:first-child{
       width:350px
    }
    [data-testid='stSidebar'][aria-expanded='true'] > div:first-child{
       width:350px
       margin-left: -350px
    }
    </style>


    """,
    unsafe_allow_html=True
)
pregnancies = st.number_input('Pregnancies')
glucose = st.number_input('Glucose')
bloodpressure = st.number_input('BloodPressure')
skinthickness = st.number_input('SkinThickness')
insulin = st.number_input('Insulin')
BMI = st.number_input('BMI')
diabetespf = st.number_input('Diabetes Pedigree Function')
age = st.number_input('Age')

submitted = st.button('Submit')
if submitted:

  df = pd.DataFrame({
      'Pregnancies': [pregnancies],
       'Glucose': [glucose],
        'BloodPressure': [bloodpressure],
         'SkinThickness': [skinthickness],
          'Insulin': [insulin],
           'BMI': [BMI],
            'DiabetesPedigreeFunction': [diabetespf],
             'Age': [age]})
  
  for col in ZERO_MEANS_MISSING:
    if df.at[0, col] == 0:
      df.at[0, col] = TRAIN_MEAN[FEATURES.index(col)]

  x = (df[FEATURES].to_numpy(dtype=float) - TRAIN_MEAN) / TRAIN_STD
  prediction = pickled_model.predict(x)[0]
  if prediction == 1:
    st.write('You are diabetic')
  else:
    st.write('You are non-diabetic')






