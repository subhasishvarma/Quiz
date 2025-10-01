class QuizBrain:
    def __init__(self,q_list):
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

    def next_question(self):
        q_no = self.question_number
        current_question = self.question_list[q_no]
        self.question_number = self.question_number+1
        user_answer = input(f"Q.{self.question_number} : {current_question.question} ,(True/False)?:")
        self.check_score(user_answer,current_question.answer)
    
    def still_has_questions(self):
        return self.question_number < len(self.question_list)
    
    def check_score(self,user_ans,correct_ans):
        if user_ans.lower() == correct_ans.lower():
            print("The Answer is Correct!!")
            self.score = self.score+1
            cur_scr = str(self.score) +"/"+ str(self.question_number)
            print("Current Score : ", cur_scr,"\n")
        else:
            print("The Answer is Incorrect!!")
            cur_scr = str(self.score) +"/"+ str(self.question_number)
            print("Current Score : ", cur_scr,"\n")