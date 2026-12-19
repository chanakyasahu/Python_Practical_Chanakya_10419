# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter

# Create a sample server log containing 20 lines.
levels = ["INFO", "WARNING", "ERROR"]
messages = [
    "User login successful",
    "Server connection is active",
    "Disk space is running low",
    "Database connection failed",
    "User logout successful"
]

with open("server.log", "w") as file:
    for i in range(20):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        level = levels[i % 3]
        message = messages[i % 5]
        file.write(f"{timestamp} {level} {message}\n")

# Read and analyze the log file.
with open("server.log", "r") as file:
    lines = file.readlines()

total_lines = len(lines)
total_words = 0
total_characters = 0
severity_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()

for line in lines:
    total_words += len(line.split())
    total_characters += len(line)
    parts = line.split()
    for level in severity_count:
        if level in parts:
            severity_count[level] += 1
    for word in parts:
        cleaned = word.lower().strip(".,:;!?")
        if cleaned not in ("info", "warning", "error"):
            word_counter[cleaned] += 1

top_words = word_counter.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "Total lines: " + str(total_lines),
    "Total words: " + str(total_words),
    "Total characters: " + str(total_characters),
    "Severity counts: " + str(severity_count),
    "Top 5 frequent words: " + str(top_words)
]

with open("report.txt", "w") as file:
    file.write("\n".join(report))

with open("audit.txt", "a") as file:
    file.write("Report generated at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print("Files created: server.log, report.txt and audit.txt")