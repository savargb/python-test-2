grade_book = {"Alice" : 96, 
              "Bob" : 90,
              "Charles" : 86,
              "Henry": 80,
              "Ethan": 78}

print("-----Student's Grade Book-----")

total_score = 0
for name in grade_book:
    total_score += grade_book[name]

class_avg = total_score/5
print("Average =",class_avg)

bestscore = max(grade_book.values())
worstscore = min(grade_book.values())

for name in grade_book:
    if grade_book[name] == bestscore:
        print("Topper = ",name,"with",bestscore)
    elif grade_book[name] == worstscore:
        print("Bottom Scorer = ",name,"with",worstscore)

print("-------------------------------")

search = input("Enter the name of the student to look up:")
result = grade_book.get(search,"not_found")

if result == "not_found":
    print("Sorry that student does not exist")
else:
    print(search,"scored: ",result)

