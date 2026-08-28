def predict_result(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"
if __name__ == "__main__":
    marks = 75
    result = predict_result(marks)
    print("Student Marks:", marks)
    print("Predicted Result", result)

