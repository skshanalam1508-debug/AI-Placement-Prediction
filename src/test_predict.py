
from predict import predict_placement

# Sample student details (illustrative)
student_data = {
    "Age": 21,
    "Gender": "Female",
    "Branch": "CSE",
    "CGPA": 8.2,
    "Attendance_Percentage": 85,
    "DSA_Problems_Solved": 200,
    "Aptitude_Score": 75,
    "Communication_Score": 70,
    "Projects_Count": 3,
    "Internships_Count": 1,
    "Certifications_Count": 4,
    "Open_Source_Contributions": 10,
    "GitHub_Contributions": 500,
    "LinkedIn_Activity_Score": 65,
    "Hackathons_Participated": 2,
    "Competitive_Programming_Rating": 1200,
    "Study_Hours_Per_Week": 20,
    "Soft_Skills_Score": 75,
    "Leadership_Experience": "Yes",
    "Extracurricular_Activities": 3
}

result = predict_placement(student_data)

print("Placement Prediction:", result["prediction"])
print("Predicted Placement Probability:",
      str(result["placement_probability"]) + "%")
