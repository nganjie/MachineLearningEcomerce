import joblib
model = joblib.load("rfm_predictive_model.pkl")
print("TYPE =", type(model))
print("CONTENT =", model)