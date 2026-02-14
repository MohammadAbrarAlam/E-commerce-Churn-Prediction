# Predicting Customer Churn to Improve Business Retention

Every lost customer silently increases acquisition costs and reduces long-term revenue. In the competitive e-commerce industry, predicting which customers are likely to leave—also known as customer churn—is crucial for designing effective retention strategies.

For this project, I selected the ecommerce_churn.xlsx dataset, which contains historical customer activity, demographics, and subscription information. The goal was to predict churn using machine learning and generate actionable insights that can help the business retain high-risk customers.

The project utilizes a modern Python data science stack, including Pandas and NumPy for data manipulation, Matplotlib and Seaborn for visualizations, and Scikit-learn for machine learning modeling. Optionally, Django can be used to deploy the model as a web application for real-time predictions.

The workflow began with data cleaning, handling missing values, removing duplicates, and encoding categorical variables. Exploratory Data Analysis (EDA) was then performed to understand patterns and relationships within the dataset. Key insights revealed that customers with low activity, certain subscription types, and shorter subscription durations were more likely to churn. Correlation heatmaps and distribution plots helped identify which features were most predictive.

Two machine learning models were trained: Logistic Regression as a baseline and Random Forest for improved accuracy. Model evaluation was conducted using accuracy, precision, recall, F1 score, and confusion matrices to visualize the performance. Random Forest outperformed Logistic Regression and also provided feature importance insights, highlighting which customer behaviors most influence churn.

The analysis revealed actionable insights: customers with high inactivity rates are at the highest risk of churn, and high-spending customers can be targeted with retention offers. Subscription type also significantly influences churn probability. These findings enable companies to proactively engage at-risk customers, reducing potential revenue loss and improving customer retention.

In conclusion, this project demonstrates how structured customer data combined with Python-based machine learning tools can translate into meaningful business outcomes. By predicting customer churn, companies can make informed decisions, create personalized retention strategies, and ultimately strengthen long-term customer relationships.

**Tech Stack / Libraries:** Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Django (optional)