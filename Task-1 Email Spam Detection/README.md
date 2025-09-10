Email Spam Detection with Machine Learning
Project Overview
This project demonstrates how to build a simple yet effective email spam detection model using a machine learning approach. The goal is to classify incoming messages as either "Ham" (legitimate) or "Spam" using natural language processing techniques and a Naive Bayes classifier.

Methodology
The model follows a standard machine learning workflow for text classification:

Data Loading and Cleaning: The spam.csv dataset is loaded, and unnecessary columns are removed. The labels ("ham" and "spam") are encoded into numerical values (0 and 1) for the model to understand.

Text Vectorization: The email messages, which are raw text, are converted into numerical features using the TF-IDF (Term Frequency-Inverse Document Frequency) method. This technique assigns a weight to each word based on its importance in the document and the entire dataset.

Model Training: A Multinomial Naive Bayes classifier is trained on the vectorized data. This model is well-suited for text classification tasks due to its simplicity and efficiency.

Model Evaluation: The model's performance is evaluated using key metrics such as Accuracy, a Classification Report, and a Confusion Matrix to show how well it distinguishes between ham and spam.

Prerequisites
To run this code, you will need to have Python and the following libraries installed. You can install them using pip:

Bash

pip install pandas scikit-learn matplotlib seaborn numpy
How to Run
Ensure you have the spam.csv dataset in the same directory as the Python script.

Run the script from your terminal:

Bash

python your_script_name.py
Results
The script will output the model's performance metrics and display a confusion matrix plot.

Accuracy: Shows the overall percentage of correctly classified emails.

Classification Report: Provides more detailed metrics like Precision, Recall, and F1-score for both "Ham" and "Spam" classes.

Confusion Matrix: A visual representation of the model's predictions, showing how many messages were correctly identified as Ham or Spam, and how many were misclassified.
