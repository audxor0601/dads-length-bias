# 필요한 Module import
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix

# 데이터 준비
df = pd.read_csv("durations.csv")
x = df[["duration"]]
y = df["label"]
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size= 0.2, stratify=y, random_state=42
)

# 기준선 찾기
clf = DecisionTreeClassifier(max_depth=1, random_state=42)
clf.fit(x_train, y_train)
th = clf.tree_.threshold[0]
print(f"찾은 기준: {th:.3f}초")

# 채점 방법 
def report(name, pred):
    tn, fp, fn, tp = confusion_matrix(y_test, pred, labels=[0, 1]).ravel()
    print(f"{name}: 재현율 {tp/(tp+fn):.4f}, 오경보율 {fp/(fp+tn):.4f}")

# 채점
report("전부 드론", [1] * len(y_test))
report("길이만 사용", clf.predict(x_test))