test_results = [
False, True, False, True, True,
True, True, False, True, True,
False, True, True, True, False
]

# calculates the number of test questions
question_number = len(test_results)

# calculates the number of correct answers
correct_answers = 0
incor=0
for answer in test_results:
    if answer==True:
        correct_answers = correct_answers+1
    else:
        incor=incor+1
per=str(correct_answers*10)+"%"
print(question_number,correct_answers,incor,per)
