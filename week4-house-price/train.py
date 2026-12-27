"""Train a Linear Regression house price model and save it."""
import joblib
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

URL = "https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv"

df = pd.read_csv(URL).drop_duplicates()
X, y = df.drop(columns="median_house_value"), df["median_house_value"]
print("Correlation with price:")
print(df.corr(numeric_only=True)["median_house_value"].sort_values(ascending=False))

numeric = X.select_dtypes("number").columns
prep = make_column_transformer(
    (make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numeric),
    (OneHotEncoder(handle_unknown="ignore"), ["ocean_proximity"]))
model = make_pipeline(prep, LinearRegression())

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print(f"R2: {r2_score(y_test, pred):.3f}")
print(f"MAE: ${mean_absolute_error(y_test, pred):,.0f}")
print(f"RMSE: ${root_mean_squared_error(y_test, pred):,.0f}")
joblib.dump(model, "house_model.joblib")
