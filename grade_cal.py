# Student Grade Calculator

def calculate_grade(average):
	if average>=90:
		return "A"
	elif average>=75:
		return "B"
	elif average>=60:
		return "C"
	elif average>=40:
		return "D"
	else:
		return "fail"

print("Student Grade Calculator")
name=input("Enter student name:")
marks=[]
subjects=int(input("Enter number of subjects"))

for I in range(subjects):
	mark=float(input(f"Enter marks for subject {i+1}: "))
	marks.append(mark)

total=sum(marks)
average=total/subjects
grade=calculate_grade(average)

print("\n RESULT")
print("NAME:", name)
print("TOTAL MARKS:", total)
print("AVERAGE:", round(average,2))
print("GRADE:", grade)