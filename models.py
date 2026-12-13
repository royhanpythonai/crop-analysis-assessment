print("classifiers")
print()
from sklearn.utils import all_estimators

estimators = all_estimators(type_filter="classifier")
for name, model in estimators:
    print(name, model)
print()
print("regressors")
print()
from sklearn.utils import all_estimators

estimators = all_estimators(type_filter="regressor")
for name, model in estimators:
    print(name, model)