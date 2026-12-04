# Curve Fitting Tool

Fit a polynomial or exponential curve to paired numeric data in Streamlit. The app plots the fitted curve over your data points and displays the equation, R², and root mean squared error (RMSE).

## Run locally

With Python and Git installed, run these commands in a terminal.

```bash
git clone https://github.com/kwangdong22/curve-fitting-tool.git
cd curve-fitting-tool
python -m pip install streamlit pandas numpy matplotlib scipy scikit-learn
python -m streamlit run curve_fitter.py
```

## Try the sample data

The sidebar starts with five points on the curve **y = x²**. Leave **Polynomial** selected and set the degree to **2**. You should see **R² = 1.0000** and **RMSE = 0.0000**.

Switch to **Exponential** to fit `y = a · exp(bx) + c` to the same points. Compare the two curves and their errors. RMSE uses the same units as your y-values.

## Use your own data

Edit the rows in the sidebar or upload a CSV with **no header row**. The first column contains x-values and the second contains y-values.

```csv
1,1
2,4
3,9
4,16
5,25
```

For a polynomial of degree *d*, use at least *d + 1* distinct x-values. The degree slider ranges from 1 to 10.
