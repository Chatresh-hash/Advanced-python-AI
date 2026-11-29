# Traditional: predict a label
from sklearn.linear_model import LogisticRegression
model = LogisticRegression().fit(X_train, y_train)
print(model.predict(X_new))       # -> [0, 1, ...]