
# Student Marks Prediction ML Project

# 1. Import Libraries
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# 2. Student Study Hours and Marks Data
hours = [1, 2, 3, 4, 5]
marks = [20, 35, 50, 65, 80]

print("Study Hours:", hours)
print("Student Marks:", marks)

# 3. Prepare Input and Output Data
X = [[1], [2], [3], [4], [5]]
y = [20, 35, 50, 65, 80]

print("Input Data:", X)
print("Output Data:", y)

# 4. Create Machine Learning Model
model = LinearRegression()

print("Model Created Successfully!")

# 5. Train the Model
model.fit(X, y)

print("Model Training Completed!")

# 6. Predict Marks for 6 Study Hours
result = model.predict([[6]])

print("Predicted Marks:", result[0])

# 7. Evaluate Model
predictions = model.predict(X)

print("Actual Marks:", y)
print("Predicted Marks:", predictions)

error = mean_absolute_error(y, predictions)

print("Mean Absolute Error:", error)

# 8. Take Student Information
print("\n--- STUDENT MARKS PREDICTION ---")

name = input("Enter Student Name: ")

# 9. Study Hours Input
try:
    study_hours = float(
        input("Enter Study Hours (0-10): ")
    )

    # 10. Validate Input
    if 0 <= study_hours <= 10:

        # 11. Predict Student Marks
        prediction = model.predict([[study_hours]])
        student_marks = prediction[0]

        print("\n--- STUDENT RESULT ---")

        print("Student Name:", name)
        print("Study Hours:", study_hours)
        print("Predicted Marks:", round(student_marks, 2))

        # 12. Grade Calculation
        if student_marks >= 80:
            print("Grade: A")

        elif student_marks >= 60:
            print("Grade: B")

        elif student_marks >= 40:
            print("Grade: C")

        else:
            print("Grade: D")

        # 13. Pass or Fail
        if student_marks >= 40:
            print("Result: PASS")

        else:
            print("Result: FAIL")

    else:
        print("Invalid Input! Enter hours between 0 and 10.")

except ValueError:
    print("Please enter a valid number!")
try:
    study_hours = float(input("Enter Study Hours (0-10): "))

    if 0 <= study_hours <= 10:
        prediction = model.predict([[study_hours]])
        student_marks = prediction[0]

        print("Predicted Marks:", round(student_marks, 2))

    else:
        print("Invalid Input!")

except ValueError:
    print("Please enter a valid number!")
