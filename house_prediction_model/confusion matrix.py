from sklearn.metrics import accuracy_score, confusion_matrix, precision_score

actual =[1,0,1,0]

predicted =  [1,0,0,1]

cm =confusion_matrix(actual, predicted)

print(cm)
print(accuracy_score(actual, predicted))
print(precision_score(actual, predicted))