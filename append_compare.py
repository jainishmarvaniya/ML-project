import nbformat

def append_comparison_cells(notebook_path):
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
        
    markdown_cell = nbformat.v4.new_markdown_cell(source="### Compare All Models\nGenerating a comparison table for all regression models used.")
    
    code_compare = """import joblib
import pandas as pd
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import os

# List of models we've trained and saved as .pkl files
model_files = {
    'Linear Regression': 'stock_market.pkl',
    'Decision Tree': 'decision_tree.pkl',
    'Random Forest': 'random_forest.pkl',
    'Random Forest (Tuned)': 'random_forest_tuned.pkl',
    'Bagging Regressor': 'bagging_model.pkl'
}

results = []

for model_name, file_name in model_files.items():
    if os.path.exists(file_name):
        try:
            loaded_model = joblib.load(file_name)
            predictions = loaded_model.predict(X_test)
            
            mse_val = mean_squared_error(y_test, predictions)
            r2_val = r2_score(y_test, predictions)
            rss_val = np.sum((y_test - predictions) ** 2)
            
            results.append({
                'Model': model_name,
                'RSS': round(rss_val, 2),
                'MSE': round(mse_val, 2),
                'R2_Score': round(r2_val, 4)
            })
        except Exception as e:
            print(f"Could not evaluate {model_name}: {e}")

# Create and display the comparison table
comparison_df = pd.DataFrame(results)
display(comparison_df)
"""
    code_cell = nbformat.v4.new_code_cell(source=code_compare)
    
    nb.cells.extend([markdown_cell, code_cell])
    
    with open(notebook_path, 'w', encoding='utf-8') as f:
        nbformat.write(nb, f)

if __name__ == "__main__":
    append_comparison_cells("stock_market.ipynb")
    print("Notebook updated successfully with comparison table.")
