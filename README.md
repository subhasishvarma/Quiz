# 🐍 Python Command-Line Quiz Game

An interactive command-line quiz game built with Python. This project demonstrates Object-Oriented Programming (OOP) principles by neatly separating the quiz logic, question data, and the main application flow into different modules.

-----

## ✨ Features

  * **Interactive Gameplay**: Presents users with a series of true/false questions.
  * **Real-time Score Tracking**: The score is updated and displayed to the user after each question.
  * **Modular OOP Design**: The code is organized into classes for questions, quiz logic, and data, making it clean and easy to maintain.
  * **Easily Customizable**: New questions can be added by simply editing the data file, without touching the core logic.
  * **Final Score Summary**: A final score is shown once all questions have been answered.

-----

## 🚀 How to Run

### Prerequisites

  * You must have **Python 3** installed on your system.

### Execution

1.  Ensure all four Python files (`main.py`, `quiz_brain.py`, `question_model.py`, `data.py`) are located in the same directory.
2.  Open a terminal or command prompt and navigate to that directory.
3.  Run the application using the following command:
    ```bash
    python main.py
    ```

The quiz will start, prompting you for answers.

-----

## 📂 Project Structure

The project's logic is divided across four files for better organization:

  * `main.py`: The **entry point** of the application. It's responsible for creating the objects and running the main game loop.
  * `quiz_brain.py`: The **engine of the quiz**. The `QuizBrain` class handles the core logic of asking questions, checking answers, and keeping score.
  * `question_model.py`: A simple **blueprint** for a question. The `question` class defines the structure for each question object (i.e., its text and answer).
  * `data.py`: Acts as the **question database**. It contains a Python list of all the questions and their correct answers.

-----

## 🔧 How to Customize

Adding your own questions is very straightforward.

1.  Open the `data.py` file.
2.  Add a new dictionary to the `question_data` list.
3.  Ensure your new dictionary follows the required format:
    ```python
    # Add this inside the question_data list in data.py
    {"text": "Your new question goes here.", "answer": "True"}
    ```
