# Task 1: AI-Powered Code Completion
# Author: Panther Gabriel Deng
# Course: AI for Software Engineering – Week 4

# Function to manually sort a list of dictionaries by a specific key

def manual_sort(data, key):
    """Sort list of dictionaries by a key manually."""
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i][key] > data[j][key]:
                data[i], data[j] = data[j], data[i]
    return data

# Example data
students = [
    {"name": "Panther", "score": 85},
    {"name": "Deng", "score": 92},
    {"name": "Gabriel", "score": 78},
]

# Sorting using manual function
sorted_students = manual_sort(students, "score")
print("Manually Sorted:", sorted_students)

# AI-suggested code version (example from Copilot)
sorted_ai = sorted(students, key=lambda x: x["score"])
print("AI Suggested Sort:", sorted_ai)
