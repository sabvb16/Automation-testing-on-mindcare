import matplotlib.pyplot as plt

# -----------------------------
# Sample Selenium test metrics
# -----------------------------
browsers = ["Chrome", "Firefox", "Safari"]
passed = [6, 6, 5]
failed = [0, 0, 1]
execution_time = [42, 50, 60]  # in seconds

# ✅ 1️⃣ Test Case Pass/Fail Bar Graph
plt.figure(figsize=(7, 4))
x = range(len(browsers))
plt.bar(x, passed, color='limegreen', label='Passed')
plt.bar(x, failed, bottom=passed, color='salmon', label='Failed')
plt.xticks(x, browsers)
plt.title("Test Case Pass/Fail Rate (Cross Browser)")
plt.xlabel("Browsers")
plt.ylabel("Number of Test Cases")
plt.legend()
plt.show()

# ✅ 2️⃣ Execution Time Comparison
plt.figure(figsize=(7, 4))
plt.plot(browsers, execution_time, marker='o', color='royalblue')
plt.title("Execution Time per Browser")
plt.xlabel("Browsers")
plt.ylabel("Execution Time (sec)")
plt.grid(True)
plt.show()

# ✅ 3️⃣ Defect Count Pie Chart
labels = ["Performance", "UI Design", "Code Errors", "Environment", "Requirement"]
values = [40, 15, 25, 10, 10]
plt.figure(figsize=(6, 6))
plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=140)
plt.title("Defect Count Distribution")
plt.show()

# ✅ 4️⃣ Test Coverage Progress (Days vs Passed Tests)
days = [1, 2, 3, 4, 5, 6]
tests_passed = [10, 25, 45, 60, 70, 80]
plt.figure(figsize=(7, 4))
plt.plot(days, tests_passed, marker='s', color='purple')
plt.title("Test Progress Over Time")
plt.xlabel("Days")
plt.ylabel("Tests Passed")
plt.grid(True)
plt.show()
