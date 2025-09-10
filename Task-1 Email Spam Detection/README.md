Email Spam Detection Model
This project is a simple but effective email spam detection model using the Multinomial Naive Bayes algorithm. It is a text classification project that identifies emails as either legitimate (Ham) or a scam (Spam).

Methodology
Data Preprocessing: Raw email text is loaded and cleaned. Unnecessary columns are removed, and text labels are converted to a numerical format (ham=0, spam=1).

Text Vectorization: A TF-IDF Vectorizer converts the email content into a numerical format that the machine learning model can understand.

Model Training: The Multinomial Naive Bayes classifier is trained on the vectorized email data.

Prediction & Evaluation: The model predicts new emails and its performance is evaluated using metrics like Accuracy, a Classification Report, and a Confusion Matrix.

Prerequisites
You need these Python libraries:

Bash

pip install pandas scikit-learn matplotlib seaborn numpy
How to Run
Place the spam.csv file in the same folder as your Python script.

Run the script from your terminal:
python your_script_name.py
