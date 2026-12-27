import requests
import matplotlib.pyplot as plt

# Fetch data from API
url = "http://127.0.0.1:5000/students"

response = requests.get(url, timeout=10)

if response.status_code == 200:

    students = response.json()

    # extract names and scores
    names = []
    scores = []

    for student in students:
        names.append(student["name"])
        scores.append(student["score"])

    # Calculate average
    if len(scores) > 0:
        average = sum(scores) / len(scores)
        print("Student SCores :")

        for i in range(len(names)):
            print(names[i], ":", scores[i])

        print("\nAverage Score : ", average)


        # Create bar chart
        plt.bar(names, scores)
        plt.xlabel("Students")
        plt.ylabel("Test Scores")
        plt.title("Student Test Scores")
        plt.show()

    else:
        print("No student record found.")

else:
    print("API request failed :", response.status_code)