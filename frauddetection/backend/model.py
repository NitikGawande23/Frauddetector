import pandas as pd
import math
import pickle


df = pd.read_csv("fraud_dataset.csv")


locations = list(df['Location'].unique())
payments = list(df['PaymentMethod'].unique())

def encode_location(loc):
    return locations.index(loc)

def encode_payment(pm):
    return payments.index(pm)

df['Location_enc'] = df['Location'].apply(encode_location)
df['PaymentMethod_enc'] = df['PaymentMethod'].apply(encode_payment)
df['Fraud_enc'] = df['Fraud'].map({'Yes':1, 'No':0})

X = df[['Amount', 'Location_enc', 'PaymentMethod_enc']].values.tolist()
y = df['Fraud_enc'].tolist()


class Node:
    def __init__(self, feature=None, threshold=None, left=None, right=None, *, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value

def entropy(y):
    total = len(y)
    counts = {}
    for label in y:
        counts[label] = counts.get(label,0) + 1
    ent = 0
    for count in counts.values():
        p = count / total
        ent -= p * math.log2(p)
    return ent

def info_gain(parent, left, right):
    n = len(parent)
    n_left = len(left)
    n_right = len(right)
    if n_left==0 or n_right==0: return 0
    return entropy(parent) - (n_left/n)*entropy(left) - (n_right/n)*entropy(right)

def best_split(X, y):
    best_gain = 0
    best_feature, best_threshold = None, None
    n_features = len(X[0])
    for feature in range(n_features):
        thresholds = set(row[feature] for row in X)
        for t in thresholds:
            left_y = [y[i] for i in range(len(y)) if X[i][feature]<=t]
            right_y = [y[i] for i in range(len(y)) if X[i][feature]>t]
            gain = info_gain(y, left_y, right_y)
            if gain>best_gain:
                best_gain = gain
                best_feature = feature
                best_threshold = t
    return best_feature, best_threshold, best_gain

def build_tree(X, y, depth=0, max_depth=5):
    if len(set(y))==1 or depth==max_depth:
        return Node(value=max(set(y), key=y.count))
    feature, threshold, gain = best_split(X, y)
    if gain==0:
        return Node(value=max(set(y), key=y.count))
    left_X = [X[i] for i in range(len(X)) if X[i][feature]<=threshold]
    left_y = [y[i] for i in range(len(y)) if X[i][feature]<=threshold]
    right_X = [X[i] for i in range(len(X)) if X[i][feature]>threshold]
    right_y = [y[i] for i in range(len(y)) if X[i][feature]>threshold]
    left_node = build_tree(left_X, left_y, depth+1, max_depth)
    right_node = build_tree(right_X, right_y, depth+1, max_depth)
    return Node(feature, threshold, left_node, right_node)


tree = build_tree(X, y, max_depth=5)


with open("model.pkl","wb") as f:
    pickle.dump((tree, locations, payments), f)

print("✅ Model trained and saved to model.pkl")
