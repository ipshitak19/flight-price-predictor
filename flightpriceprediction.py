import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Clean_Dataset.csv")
df.drop(columns=['Unnamed: 0', 'flight', 'duration'], axis=1, inplace=True)

dictionary_map = {
    'airline': {'SpiceJet': 0, 'AirAsia': 1, 'Vistara': 2, 'GO_FIRST': 3, 'Indigo': 4, 'Air_India': 5},
    'source_city': {'Delhi': 0, 'Mumbai': 1, 'Bangalore': 2, 'Kolkata': 3, 'Hyderabad': 4, 'Chennai': 5},
    'destination_city': {'Delhi': 0, 'Mumbai': 1, 'Bangalore': 2, 'Kolkata': 3, 'Hyderabad': 4, 'Chennai': 5},
    'departure_time': {'Evening': 0, 'Early_Morning': 1, 'Morning': 2,'Afternoon': 3, 'Night': 4, 'Late_Night': 5},
    'arrival_time': {'Evening': 0, 'Early_Morning': 1, 'Morning': 2, 'Afternoon': 3, 'Night': 4, 'Late_Night': 5},
    'stops': {'zero': 0, 'one': 1, 'two_or_more': 2},
    'class': {'Economy': 0, 'Business': 1}
}
for column, mapping in dictionary_map.items():
    df[column] = df[column].map(mapping)

df.dropna(inplace=True)
print(df.isnull().sum())
print(df.info())



