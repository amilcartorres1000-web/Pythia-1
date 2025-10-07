import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

sig = pd.read_csv("higgs_muons.csv")
bg = pd.read_csv("background_muons.csv")

sig["label"] = 1
bg["label"] = 0

data = pd.concat([sig, bg], ignore_index=True)
X = data[["px","py","pz","E","m"]]
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.3)
clf = RandomForestClassifier(n_estimators=100)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print(classification_report(y_test,y_pred))

#df_bg = pd.DataFrame(data_bg)
#df_bg.to_csv("background_muons.csv", index=False)