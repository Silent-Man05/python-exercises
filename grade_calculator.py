marks = int(input("Enter marks: "))

if marks >= 80 and marks <= 100:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

elif marks >= 50:
    print("Grade: D")

elif marks >= 0:
    print("Grade: F")

else:
    print("Invalid marks")
