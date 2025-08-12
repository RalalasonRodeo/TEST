import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

# Charger dataset (assure-toi que 'car_data.csv' est dans le même dossier)
df = pd.read_csv("carvana_car_sold-2022-08.csv")
print(df)


# # Colonnes utilisées - adapte selon ton dataset
# categorical_cols = ["make", "model", "trim"]  # ou 'brand', 'model', 'fuel_type' selon dataset
# numeric_cols = ["year", "miles"]

# X = df[categorical_cols + numeric_cols]
# y = df["sold_price"]

# # Prétraitement des données catégoriques
# preprocessor = ColumnTransformer(
#     transformers=[
#         ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
#     ],
#     remainder="passthrough"
# )

# # Pipeline modèle
# model = Pipeline([
#     ("preprocessor", preprocessor),
#     ("regressor", RandomForestRegressor(n_estimators=100, random_state=42))
# ])

# # Entraînement
# model.fit(X, y)

# # Sauvegarde modèle
# joblib.dump(model, "car_price_model.pkl")
# print("Modèle sauvegardé en 'car_price_model.pkl'")
