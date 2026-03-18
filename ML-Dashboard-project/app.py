import tkinter as tk
from tkinter import messagebox
from unittest import result
import matplotlib.pyplot as plt
import sys ,os

sys.path.append(os.path.abspath("src"))

from src.preprocessing import handle_missing, load_data, select_features, scale_data
from src.clustering import run_kmeans 



# Global Variables
df = None

# Load Data
def load_dataset():
    global df
    df = load_data("data/marketing_campaign.csv")
    df = handle_missing(df)

    messagebox.showinfo("Success", "Data loaded and preprocessed successfully!")

# Run Clustering
def run_model():
    global df
    if df is None:
        messagebox.showerror("Error", "Data not loaded. Please load the data first.")
        return

 # Remove outliers
    f = df[df["Income"] < 200000]

    
    X = select_features(df)
    X_scaled = scale_data(X)

    
    labels, _ = run_kmeans(X_scaled)
    df["Cluster"] = labels

    print("Cluster added ✅")

    summary = df.groupby("Cluster")[["Income", "MntWines"]].mean()
    for i, row in summary.iterrows():
        if row["Income"] > 70000:
            print(f"Cluster {i}: High Value Customers")
        elif row["Income"] > 40000:
            print(f"Cluster {i}: Mid Value Customers")
        else:
            print(f"Cluster {i}: Low Value Customers")

    messagebox.showinfo("Success", "Clustering completed successfully!")
    
 # Show Graph
def show_graph():
     if df is None or "Cluster" not in df.columns:
            messagebox.showerror("Error", "Clustering not completed. Please run the model first.")
            return

     plt.scatter(df["Income"], df["MntWines"], c=df["Cluster"], cmap="viridis")
     plt.colorbar(label="Cluster")
     plt.xlabel("Income")
     plt.ylabel("Wine Spending")
     plt.title("Customer Segmentation")
     plt.show()

# Show Summary
def show_summary():
    if df is None or "Cluster" not in df.columns:
        messagebox.showinfo("Error", "Clustering not Completed.")
        return
    summary = df.groupby("Cluster")[["Income", "MntWines"]].mean()

    result = "💹 Customer Segmentation Insights\n\n"

    for i, row in summary.iterrows(): 
        count = len([df["Cluster"] == i])
        if row["Income"] > 70000:
          label = "High-Value Customers 💰"
        elif row["Income"] > 40000:
             label = "Mid-Value Customers😊"
        else:
             label = "Low-Vaue Customers ⚠️"
        result += f"Cluster {i}:/n"
        result += f" Type: {label}\n"
        result += f" Customers: {count}\n"
        result += f" Avg Income:{int(row['Income'])}\n"
        result += f" Avg Spending!:{int(row['MntWines'])}\n\n"
        
    result_label.config(text=result)

# Gui Window
root = tk.Tk()
root.title("Customer Segmentation Dashboard")
root.geometry("600x400")
root.configure(bg="#1e1e2f")   # dark background

# Title
title = tk.Label(root, text="Customer Segmentation Dashboard",
                 font=("Arial", 16, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=20)

# Frame for buttons
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

# Buttons
btn_style = {
    "font": ("Arial", 12),
    "width": 20,
    "bg": "#4CAF50",
    "fg": "white",
    "bd": 0,
    "padx": 10,
    "pady": 5
}

tk.Button(frame, text="Load Data", command=load_dataset, **btn_style).pack(pady=10)
tk.Button(frame, text="Run Clustering", command=run_model, **btn_style).pack(pady=10)
tk.Button(frame, text="Show Graph", command=show_graph, **btn_style).pack(pady=10)
tk.Button(frame, text="Show Summary", command=show_summary, **btn_style).pack(pady=10)

result_label = tk.Label(root, text="Results will Appear Here!...", font=("Arial", 11), bg= "#1e1e2f", fg="white", justify="left")
result_label.pack(pady=20)

root.mainloop()