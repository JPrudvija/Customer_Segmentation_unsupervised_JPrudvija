from sklearn.metrics import silhouette_score

def evaluate(data, labels):
    return silhouette_score(data, labels)