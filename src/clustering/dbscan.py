from sklearn.cluster import DBSCAN

def run_dbscan(data):
    model = DBSCAN()
    return model.fit_predict(data)