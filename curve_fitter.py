import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from sklearn.metrics import r2_score, mean_squared_error # You might need to pip install scikit-learn

# Define the exponential function
def exponent_func(x, a, b, c):
    return a * np.exp(b * x) + c

st.title('Statistical Curve Fitter & Analyzer')

upload_csv = st.file_uploader('Upload your file')
graph = st.selectbox('Select Regression Model', ['Polynomial', 'Exponential', 'Bar Graph'])

# --- Data Loading ---
if upload_csv:
    try: 
        data = pd.read_csv(upload_csv, header=None)
        x = data.iloc[:, 0]
        y = data.iloc[:, 1]
        x_array = np.array(x, dtype=float)
        y_array = np.array(y, dtype=float)
    except ValueError:
        st.error('Please check your CSV file format')
else:  
    with st.sidebar:
        st.header("Manual Input")
        data_input = pd.DataFrame({"x_col": [1, 2, 3, 4, 5], "y_col": [1, 4, 9, 16, 25]}) 
        edited_input = st.data_editor(data_input, num_rows='dynamic')
        x_array = np.array(edited_input['x_col'], dtype=float)
        y_array = np.array(edited_input['y_col'], dtype=float)

# --- Plotting & Analysis ---
fig, ax = plt.subplots()

if graph == 'Bar Graph':
    ax.bar(x_array, y_array)
    ax.set_title('Distribution Analysis')

elif graph == 'Polynomial':
    degree = st.slider('Polynomial Degree', 1, 10, 2)
    
    # 1. Calculate the Fit
    coefficients = np.polyfit(x_array, y_array, degree)
    poly_func = np.poly1d(coefficients)
    
    # 2. Generate smooth line
    func_x = np.linspace(min(x_array), max(x_array), 500)
    func_y = poly_func(func_x)
    
    # 3. Calculate Metrics
    predicted_y = poly_func(x_array)
    r2 = r2_score(y_array, predicted_y)
    rmse = np.sqrt(mean_squared_error(y_array, predicted_y))

    # Plot
    ax.plot(func_x, func_y, label=f'Degree {degree} Fit', color='red')
    ax.scatter(x_array, y_array, label='Original Data')
    ax.legend()
    ax.set_title(f'Polynomial Regression ($R^2$: {r2:.4f})')
    
    st.pyplot(fig)

    # 4. Display Stats
    st.subheader("Model Performance Analysis")
    col1, col2 = st.columns(2)
    col1.metric("R² Score", f"{r2:.4f}")
    col2.metric("RMSE", f"{rmse:.4f}")
    
    # --- NEW: Pretty Equation Printer ---
    # This loop builds a clean string like "y = 2.00x^2 + 1.00x + 1.00"
    equation_str = "y = "
    for i, coeff in enumerate(coefficients):
        power = degree - i
        sign = " + " if coeff >= 0 else " - "
        coeff_val = abs(coeff)
        
        # Only show terms greater than small threshold (removes e-14 noise)
        if coeff_val > 0.0001 or power == 0: 
            if power == 0:
                equation_str += f"{sign}{coeff_val:.2f}"
            elif power == 1:
                equation_str += f"{sign}{coeff_val:.2f}x"
            else:
                equation_str += f"{sign}{coeff_val:.2f}x^{power}"
    
    # Clean up leading " + "
    if equation_str.startswith("y =  + "):
        equation_str = equation_str.replace("y =  + ", "y = ")
    
    st.info(f"Generated Equation: {equation_str}")
    
elif graph == 'Exponential':
    try:
        # 1. Calculate Fit
        popt, pcov = curve_fit(exponent_func, x_array, y_array, p0=[1, 0.1, 1], maxfev=5000)
        
        # 2. Generate smooth line
        func_x = np.linspace(min(x_array), max(x_array), 500)
        func_y = exponent_func(func_x, *popt)
        
        # 3. Calculate Metrics
        predicted_y = exponent_func(x_array, *popt)
        r2 = r2_score(y_array, predicted_y)
        rmse = np.sqrt(mean_squared_error(y_array, predicted_y))
        
        # Plot
        ax.plot(func_x, func_y, label='Exponential Fit', color='blue')
        ax.scatter(x_array, y_array, label='Original Data')
        ax.legend()
        ax.set_title(f'Exponential Regression ($R^2$: {r2:.4f})')
        st.pyplot(fig)
        
        # 4. Display Stats
        st.subheader("Model Performance Analysis")
        col1, col2 = st.columns(2)
        col1.metric("R² Score", f"{r2:.4f}")
        col2.metric("RMSE", f"{rmse:.4f}")
        
        st.info(f"Equation: y = {popt[0]:.2f} * e^({popt[1]:.2f}x) + {popt[2]:.2f}")

    except RuntimeError:
        st.error("Exponential fit failed. Data may not follow an exponential trend.")