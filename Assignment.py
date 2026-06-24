#students performance ranking system


data = [
    ('Chioma',[56,40,57,70]),
    ('Chinaza',[30, 65, 80, 49]),
    ('Don',[90, 55, 20, 55]),
    ('David',[45, 68, 40, 70]),
    ('Joy',[56, 69, 60, 12])
]

score_list = [45,67,56,80,67,56,89]
def calculate_average(score_list):
    total = sum(score_list)
    count = len(score_list)
    average = total/count
    return average

print(f'Average of {score_list}  is {calculate_average(score_list)}')
print()

def get_grade(average):
    if average >= 70:
        grade ="A"
        remark = "Excellent"
    elif average >=60:
        grade = "B"
        remark ="very good"
    elif average >=50 :
        grade = "C"
        remark ='Good'
    elif average >=40:
        grade = "D"
        remark ="Pass"
    elif  average >=30:
        grade = "E"
        remark="poor"
    else:
        grade ="F"
        remark ="Fail"
    return grade,remark


# average_score = int(input('Enter your average: '))
# grade,remark = get_grade(average_score) 
# print(f'Your grade is {grade} ; {remark} result')

def rank_students(data):
    student_report = []
    for dt in data:
        scores = sum(dt[1])
        count = len(dt[1])
        average = scores/count

        student_report.append([dt[0],average])

    for i in range(len(student_report)):
        for j in range(i + 1, len(student_report)):
            if student_report[i][1] < student_report[j][1]:
               student_report[i][1],student_report[j][1] = student_report[j][1],student_report[i][1]
    print('Position | Name | Average | Grade | Remark')
    for index,i in enumerate(student_report,start=1):
        grade,remark = get_grade(i[1])

        print(f'{index} {i[0]} | {i[1]} | {grade} |{ remark}')
   

rank_students(data)


