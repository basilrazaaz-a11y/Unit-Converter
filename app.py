import streamlit as st
import requests
from streamlit_lottie import st_lottie

# --- Page Config ---
st.set_page_config(page_title="UET Mechanical Tool", page_icon="⚙️", layout="wide")

# --- Asset Loading ---
def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Lottie Animations
lottie_mech = load_lottieurl("https://assets10.lottiefiles.com/packages/lf20_v78hb9sb.json")
lottie_density = load_lottieurl("https://assets9.lottiefiles.com/packages/lf20_6w8mlyxk.json")

# --- Header Section with Logo ---
col_logo, col_title = st.columns([1, 4])

with col_logo:
    # Official UET Taxila Logo from Web
    st.image("https://web.uettaxila.edu.pk/uet/Logo/logo.png", width=120)

with col_title:
    st.title("Mechanical Engineering Suite")
    st.markdown(f"### Developed by: **Basil Raza** | Roll No: **25-ME-96**")
    st.caption("University of Engineering and Technology, Taxila")

st.divider()

# --- Sidebar Navigation ---
with st.sidebar:
    st_lottie(lottie_mech, height=150, key="side_gear")
    st.header("Navigation")
    option = st.radio("Go To:", ["Unit Converter", "Material Density Checker", "About"])

# --- Function 1: Advanced Unit Converter ---
if option == "Unit Converter":
    st.header("🔄 Multi-Unit Converter")
    
    cat = st.selectbox("Select Dimension", ["Pressure", "Torque", "Power", "Temperature", "Length"])
    
    c1, c2 = st.columns(2)
    
    if cat == "Pressure":
        units = {"Pascal": 1, "Bar": 1e5, "PSI": 6894.76, "Atm": 101325, "MPa": 1e6}
    elif cat == "Torque":
        units = {"N-m": 1, "lb-ft": 1.3558, "kg-m": 9.806, "kN-m": 1000}
    elif cat == "Power":
        units = {"Watts": 1, "Kilowatts": 1000, "Horsepower (hp)": 745.7, "BTU/hr": 0.293}
    elif cat == "Length":
        units = {"Meters": 1, "mm": 0.001, "Inches": 0.0254, "Feet": 0.3048, "Microns": 1e-6}
    
    if cat != "Temperature":
        with c1:
            val = st.number_input("Input Value", value=1.0, step=0.1)
            u_from = st.selectbox("From", list(units.keys()))
        with c2:
            u_to = st.selectbox("To", list(units.keys()))
            # Math: (Value * From_Factor) / To_Factor
            res = (val * units[u_from]) / units[u_to]
            st.metric("Result", f"{res:.4f} {u_to}")
    else:
        # Temperature has unique linear scales
        with c1:
            val = st.number_input("Input Value", value=25.0)
            u_from = st.selectbox("From", ["Celsius", "Fahrenheit", "Kelvin"])
        with c2:
            u_to = st.selectbox("To", ["Celsius", "Fahrenheit", "Kelvin"])
            # Conversion logic
            if u_from == u_to: res = val
            elif u_from == "Celsius" and u_to == "Fahrenheit": res = (val * 9/5) + 32
            elif u_from == "Celsius" and u_to == "Kelvin": res = val + 273.15
            elif u_from == "Fahrenheit" and u_to == "Celsius": res = (val - 32) * 5/9
            elif u_from == "Fahrenheit" and u_to == "Kelvin": res = (val - 32) * 5/9 + 273.15
            elif u_from == "Kelvin" and u_to == "Celsius": res = val - 273.15
            elif u_from == "Kelvin" and u_to == "Fahrenheit": res = (val - 273.15) * 9/5 + 32
            st.metric("Result", f"{res:.2f} °{u_to[0]}")

# --- Function 2: Density Checker ---
elif option == "Material Density Checker":
    col_text, col_anim = st.columns([2, 1])
    
    with col_text:
        st.header("🔬 Material Properties")
        densities = {
            "Steel (Mild)": 7850, "Stainless Steel": 8000, "Aluminum 6061": 2700,
            "Copper": 8960, "Titanium": 4500, "Brass": 8500, "Water": 1000
        }
        mat = st.selectbox("Select Material", list(densities.keys()))
        st.success(f"Standard Density of {mat}: **{densities[mat]} kg/m³**")
        
        vol = st.number_input("Enter Volume (m³)", value=1.0)
        st.info(f"Total Mass: **{vol * densities[mat]:,.2f} kg**")

    with col_anim:
        st_lottie(lottie_density, height=250)

# --- About Section ---
else:
    st.balloons()
    st.header("Project Details")
    st.write("This application is designed for quick mechanical engineering calculations.")
    st.info("**Student Name:** Basil Raza  \n**Roll Number:** 25-ME-96  \n**Department:** Mechanical Engineering")
