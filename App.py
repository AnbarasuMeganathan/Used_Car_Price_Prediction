import streamlit as st
import numpy as np
import pickle

model=pickle.load(open("Used_car_price_model.pkl","rb"))

st.set_page_config(page_title="Used Car Price Prediction",layout="wide")
st.title("🚗 Used Car Price Prediction App")
st.markdown("Predict the resale price of a used car based on its specifications.")

st.sidebar.header("Input Car Details")

Insurance_map={'Third Party':1,'Comprehensive':0,'Unknown':2}
Fuel_map={'Petrol':4,'Diesel':1,'LPG':3,'CNG':0,'Electric':2}
Transmission_map={'Manual':1,'Automatic':0}
City_map={'Bangalore':0,'Chennai':1,'Delhi':2,'Hyderabad':3,'Jaipur':4,'Kolkata':5}
Brand_map={'Audi':0,'BMW':1,'Chevrolet':2,'Citroen':3,'Datsun':4,'Fiat':5,'Ford':6,'Hindustan Motors':7,'Honda':8,'Hyundai':9,'Isuzu':10,'Jaguar':11,'Jeep':12,'Kia':13,'Land Rover':14,'Mahindra':16,'Mahindra Renault':24,'Mahindra Ssangyong':18,'Maruti':19,'MG':15,'Mercedes-Benz':20,'Mini':21,'Mitsubishi':22,'Nissan':23,'Opel':25,'Renault':25,'Skoda':26,'Tata':27,'Toyota':28,'Volkswagen':29,'Volvo':30}
Body_map={'Hatchback':2,'SUV':6,'Sedan':7,'MUV':3,'Coupe':1,'Minivans':4,'Wagon':8,'Pickup Trucks':5,'Convertibles':0}

col1,col2,col3=st.columns(3)

with col1:
    Insurance=st.selectbox("Insurance Validity",list(Insurance_map.keys()))
    Fuel=st.selectbox("Fuel Type",list(Fuel_map.keys()))
    Transmission=st.selectbox("Transmission",list(Transmission_map.keys()))
    City=st.selectbox("City",list(City_map.keys()))
    Brand=st.selectbox("Brand",list(Brand_map.keys()))
    Body=st.selectbox("Body Type",list(Body_map.keys()))

with col2:
    Mileage=st.number_input("Mileage (km/l)",min_value=5.0,max_value=200.0,value=18.0)
    Max_Power=st.number_input("Max Power (bhp)",min_value=30.0,max_value=500.0,value=100.0)
    Torque=st.number_input("Torque (Nm)",min_value=10.0,max_value=800.0,value=120.0)
    No_Cylinder=st.number_input("No of Cylinders",min_value=2,max_value=12,value=4)
    Engine_Displacement=st.number_input("Engine Displacement (cc)",min_value=600.0,max_value=6000.0,value=1200.0)
    Km_driven=st.number_input("Km Driven",min_value=1000.0,max_value=400000.0,value=50000.0)

with col3:
    Model_Year=st.number_input("Model Year",min_value=1980,max_value=2025,value=2018)
    Owner_No=st.number_input("Owner Number",min_value=0,max_value=5,value=1)
    Seats=st.number_input("No. of Seats",min_value=2,max_value=10,value=5)
    Length=st.number_input("Length (mm)",min_value=3000.0,max_value=6000.0,value=4000.0)
    Width=st.number_input("Width (mm)",min_value=1400.0,max_value=2500.0,value=1700.0)
    Height=st.number_input("Height (mm)",min_value=1300.0,max_value=2200.0,value=1500.0)
    WheelBase=st.number_input("Wheel Base (mm)",min_value=1800.0,max_value=3500.0,value=2500.0)
    KerbWeight=st.number_input("Kerb Weight (kg)",min_value=600.0,max_value=3000.0,value=1100.0)

features=np.array([[
    Insurance_map[Insurance],
    Fuel_map[Fuel],
    Transmission_map[Transmission],
    Mileage,
    Max_Power,
    Torque,
    No_Cylinder,
    Length,
    Width,
    Height,
    WheelBase,
    KerbWeight,
    City_map[City],
    Engine_Displacement,
    Km_driven,
    Model_Year,
    Owner_No,
    Seats,
    Brand_map[Brand],
    Body_map[Body]
]])

if st.button("🔍 Predict Price"):
    prediction=model.predict(features)[0]
    st.success(f"💰 **Predicted Used Car Price:** ₹ {prediction:,.2f}")
    st.balloons()
