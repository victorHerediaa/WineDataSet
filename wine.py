from matplotlib import pyplot as plt
from sklearn import tree
from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split


#para hacer lo del fit necesitas hacer lo del random del 80% 20%
wine = load_wine()
x, y = wine.data, wine.target
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.20,random_state=18)
tree1 = DecisionTreeClassifier(random_state=0, max_depth=2)
tree2 = tree1.fit(x_train, y_train)
rules = export_text(tree2, feature_names=wine.feature_names)
print(rules)
print("Precisión en datos de prueba:", tree2.score(x_test, y_test))
tree.plot_tree(tree2, feature_names=wine.feature_names, class_names=wine.target_names, filled=True)
plt.show()