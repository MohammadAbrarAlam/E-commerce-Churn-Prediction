# Extra utilities / bonus code

# Example: Compare Logistic Regression vs Random Forest visually
import matplotlib.pyplot as plt

models = ['Logistic Regression', 'Random Forest']
accuracy = [0.82, 0.91]  # Example values
f1_score = [0.79, 0.90]

plt.figure(figsize=(8,5))
plt.bar(models, accuracy, color='skyblue', label='Accuracy')
plt.bar(models, f1_score, color='orange', alpha=0.7, label='F1 Score')
plt.title("Model Comparison")
plt.ylabel("Score")
plt.legend()
plt.show()
