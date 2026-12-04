# Decision Tree Classifier using ID3 (no external libraries)

data = [
    ["Sunny", "Hot", "No"],
    ["Sunny", "Mild", "No"],
    ["Overcast", "Hot", "Yes"],
    ["Rain", "Mild", "Yes"],
    ["Rain", "Cool", "Yes"],
    ["Overcast", "Cool", "Yes"],
    ["Sunny", "Cool", "Yes"],
    ["Rain", "Hot", "No"]
]
features = ["Outlook", "Temperature"]

def entropy(rows):
    from math import log2
    total = len(rows)
    counts = {}
    for row in rows:
        counts[row[-1]] = counts.get(row[-1], 0) + 1
    return -sum((n / total) * log2(n / total) for n in counts.values())

def majority(rows):
    counts = {}
    for row in rows:
        counts[row[-1]] = counts.get(row[-1], 0) + 1
    return max(counts, key=counts.get)

def build_tree(rows, available):
    labels = [row[-1] for row in rows]
    if len(set(labels)) == 1:
        return labels[0]
    if not available:
        return majority(rows)

    base = entropy(rows)
    best_feature = max(
        available,
        key=lambda f: base - sum(
            len(group) / len(rows) * entropy(group)
            for value in set(row[f] for row in rows)
            for group in [[r for r in rows if r[f] == value]]
        )
    )

    tree = {"feature": best_feature, "branches": {}}
    for value in set(row[best_feature] for row in rows):
        subset = [r for r in rows if r[best_feature] == value]
        tree["branches"][value] = build_tree(
            subset, [f for f in available if f != best_feature]
        )
    return tree

def predict(tree, sample):
    if not isinstance(tree, dict):
        return tree
    feature = tree["feature"]
    value = sample[feature]
    if value not in tree["branches"]:
        return "Unknown"
    return predict(tree["branches"][value], sample)

tree = build_tree(data, list(range(len(features))))
print("Decision Tree:", tree)

test = {"Outlook": "Sunny", "Temperature": "Cool"}
print("Test Data:", test)
print("Prediction:", predict(tree, test))
