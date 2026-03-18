def interpret_clusters(df):
    summary = df.groupby("Cluster")[["Income", "MntWines"]].mean()
    print("\nCluster Summary:\n", summary)