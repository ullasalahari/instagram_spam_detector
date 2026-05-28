# AI-Based Instagram Spam Detection System

## Project Overview

This project detects whether an Instagram comment is spam or not spam using Machine Learning and Natural Language Processing (NLP).

Spam comments are common on social media platforms. This system helps identify unwanted comments such as fake promotions, free follower scams, and suspicious advertisements.

## Objective

To classify Instagram comments into:

* Spam
* Not Spam

## Technologies Used

* Python
* Flask
* Machine Learning
* NLP (Natural Language Processing)
* Scikit-learn
* TF-IDF Vectorizer
* Naive Bayes Algorithm

## Dataset Used

A custom dataset of spam and non-spam comments was used for training the model.

## Project Workflow

1. Data collection using CSV dataset
2. Text preprocessing
3. Feature extraction using TF-IDF
4. Model training using Naive Bayes
5. Real-time spam prediction through Flask web application

## Features

* Detects spam comments instantly
* User-friendly web interface
* Fast prediction system
* Machine learning-based detection

## How to Run the Project

1. Install required libraries:

pip install -r requirements.txt

2. Train the model:

python train_model.py

3. Run the Flask application:

python app.py

4. Open browser and visit:

http://127.0.0.1:5000

## Future Enhancements

* Instagram API integration
* Better accuracy with larger dataset
* Deep learning models like BERT/ALBERT
* Dashboard for spam analytics

## Conclusion

This project successfully detects spam comments using NLP and Machine Learning techniques and can help improve social media safety.
