import pandas as pd

df = pd.read_excel("steels.xlsx")

# Chemical composition inputs
composition_cols = [
    'Al', 'Cu', 'Mn', 'N', 'Ni', 'Ti',
    'S', 'Fe', 'Zr', 'P', 'Si', 'V',
    'Mo', 'Co', 'C', 'Nb', 'B', 'Cr'
]

# Processing input
processing_col = 'Processing condition'

# Mechanical property outputs
output_cols = [
    '(Ultimate) Tensile strength (MPa)',
    'Yield strength (MPa)',
    'Ductility (%)'
]

print("Number of data points:", len(df))

print("\nEXAMPLE ROW:")
print(df.iloc[0].to_string())

print("\nDATA TYPES:")
print(df.dtypes.to_string())

print("\nMISSING VALUES:")
print(df.isnull().sum().to_string())

print("\nPROCESSING CONDITIONS:")
print(df['Processing condition'].value_counts(dropna=False))