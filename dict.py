marks = {
    "Python":90,
    "JS":100,
    "PHP":50
}

total = 0

for sub,mark in marks.items():
    print(sub , ":", mark)
    total += mark

average = total/len(marks)

print("Total is : ",total)

print("average is : ",average)