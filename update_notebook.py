import nbformat

def append_cells(notebook_path):
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
        
    markdown_cell_cv = nbformat.v4.new_markdown_cell(source="### 3. Cross-Validation (5-Fold)")
    
    code_cv = """from sklearn.model_selection import cross_val_score
import numpy as np

# Run 5-fold cross-validation on the training data
cv_scores = cross_val_score(model, X_train, y_train, cv=5)

print("CV Scores:", cv_scores)
print("Average CV Score:", np.mean(cv_scores))
print("Score Spread (Std Dev):", np.std(cv_scores))
"""
    code_cell_cv = nbformat.v4.new_code_cell(source=code_cv)
    
    markdown_cell_tune = nbformat.v4.new_markdown_cell(source="### Hyperparameter Tuning (Linear Regression)")
    
    code_tune = """from sklearn.model_selection import GridSearchCV

# Linear Regression has limited hyperparameters, we can tune fit_intercept
param_grid = {'fit_intercept': [True, False]}

grid = GridSearchCV(LinearRegression(), param_grid, cv=5)
grid.fit(X_train, y_train)

best_model = grid.best_estimator_

print("Best Parameters:", grid.best_params_)
print("Best CV Score from GridSearch:", grid.best_score_)
"""
    code_cell_tune = nbformat.v4.new_code_cell(source=code_tune)
    
    markdown_cell_retest = nbformat.v4.new_markdown_cell(source="### Re-test the Tuned Model on Test Set")
    
    code_retest = """# Re-test the tuned model on the test set
tuned_test_score = best_model.score(X_test, y_test)
print("Tuned Model Testing Score:", tuned_test_score)

# Confirm if score improved
if tuned_test_score > test_score:
    print("The score improved!")
else:
    print("The score did not improve. Original testing score was:", test_score)
"""
    code_cell_retest = nbformat.v4.new_code_cell(source=code_retest)
    
    nb.cells.extend([
        markdown_cell_cv, code_cell_cv, 
        markdown_cell_tune, code_cell_tune, 
        markdown_cell_retest, code_cell_retest
    ])
    
    with open(notebook_path, 'w', encoding='utf-8') as f:
        nbformat.write(nb, f)

if __name__ == "__main__":
    append_cells("stock_market.ipynb")
    print("Notebook updated successfully.")
