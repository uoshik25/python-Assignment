'''
Description: Calculates BMI and categorizes health status for individuals 
in the health_data.csv file.
'''
import pandas as pd

def calculate_bmi_status():
    try:
        df = pd.read_csv("/home/potato/Documents/python/assingnment4/health_data.csv") # [cite: 73]
        
        # Calculate BMI [cite: 75]
        # Note: Height assumed to be in meters
        df['BMI'] = df['weight'] / (df['height'] ** 2)
        
        # Categorize Health Status [cite: 76]
        def get_status(bmi):
            if bmi < 18.5: return "Underweight" # [cite: 77]
            elif 18.5 <= bmi <= 24.9: return "Healthy range" # [cite: 78]
            elif 25 <= bmi <= 29.9: return "Overweight risk" # [cite: 79]
            elif 30 <= bmi <= 34.9: return "High risk" # [cite: 80]
            else: return "Critical health condition" # [cite: 81]

        df['Health_Status'] = df['BMI'].apply(get_status) # [cite: 73]
        
        print(df[['weight', 'height', 'BMI', 'Health_Status']].head())
        
    except FileNotFoundError:
        print("Error: 'health_data.csv' not found.")

if __name__ == "__main__":
    calculate_bmi_status()