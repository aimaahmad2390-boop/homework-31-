import matplotlib.pyplot as plt

# Sample dataset
students = ['A', 'B', 'C', 'D', 'E']
marks = [85, 70, 92, 60, 78]
hours = [5, 3, 6, 2, 4]
attendance = [90, 80, 95, 75, 88]

# Line Plot - Marks
plt.figure(figsize=(8,5))
plt.plot(students, marks, marker='o')
plt.title("Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid()
plt.show()

# Bar Chart - Hours Studied
plt.figure(figsize=(8,5))
plt.bar(students, hours)
plt.title("Hours Studied by Each Student")
plt.xlabel("Students")
plt.ylabel("Hours Studied")
plt.show()

# Scatter Plot - Hours vs Marks
plt.figure(figsize=(8,5))
plt.scatter(hours, marks)
plt.title("Hours Studied vs Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.grid()
plt.show()

# Pie Chart - Attendance
plt.figure(figsize=(7,7))
plt.pie(attendance, labels=students, autopct="%1.1f%%")
plt.title("Attendance Distribution")
plt.show()
