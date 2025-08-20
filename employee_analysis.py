# employee_analysis.py
# Author: 23f2004491@ds.study.iitm.ac.in

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import io

# ------------------------
# 1. Load dataset
# ------------------------
data = """employee_id,department,region,performance_score,years_experience,satisfaction_rating
EMP001,Operations,Asia Pacific,68.57,15,4.7
EMP002,Operations,Europe,94.14,1,4.1
EMP003,Operations,Asia Pacific,71.16,4,3.3
EMP004,Marketing,Europe,76.61,5,4.8
EMP005,Sales,Middle East,65.85,3,3.1
EMP006,R&D,North America,88.20,6,4.9
EMP007,R&D,Europe,92.15,8,4.5
EMP008,Finance,Asia Pacific,74.50,10,3.9
EMP009,Sales,North America,81.30,7,4.2
EMP010,R&D,Asia Pacific,90.70,12,4.6
"""

df = pd.read_csv(io.StringIO(data))

# ------------------------
# 2. Frequency count for R&D department
# ------------------------
rd_count = (df["department"] == "R&D").sum()
print(f"Frequency count for R&D department: {rd_count}")

# ------------------------
# 3. Create histogram of departments
# ------------------------
plt.figure(figsize=(8, 6))
sns.set_style("whitegrid")
ax = sns.histplot(df["department"], discrete=True, shrink=0.8, color="skyblue", edgecolor="black")
plt.title("Employee Count by Department", fontsize=14)
plt.xlabel("Department")
plt.ylabel("Frequency")
plt.xticks(rotation=30)
plt.tight_layout()

# Save the plot
plt.savefig("department_histogram.png")

# ------------------------
# 4. Export to HTML
# ------------------------
html_content = f"""
<html>
<head>
<title>Employee Performance Analysis</title>
</head>
<body>
<h2>Business Case: Employee Performance Analysis</h2>
<p><b>Email (for verification):</b> 23f2004491@ds.study.iitm.ac.in</p>
<p><b>Frequency count for R&D department:</b> {rd_count}</p>
<img src="department_histogram.png" alt="Histogram of Departments">
</body>
</html>
"""

with open("employee_analysis.html", "w") as f:
    f.write(html_content)
