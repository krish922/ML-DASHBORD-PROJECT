from sklearn.cluster import KMeans

def run_Kmean(X_Scaled, n_Clusters=3):
    model = KMeans(n_clusters=n_Clusters,random_state=42)
    labels = model.fit_predict(X_Scaled)
    return labels, model 