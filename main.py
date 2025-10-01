from quiz_brain import QuizBrain
from question_model import question
from data import question_data

q_list = []
for i in range(0,12):
    q_list.append(question(question_data[i]['text'],question_data[i]['answer'])
) 

quiz = QuizBrain(q_list)

while quiz.still_has_questions():
    quiz.next_question()

print("You have completed the quiz!!")
print("Your final score was : ",quiz.score,"/",quiz.question_number)
