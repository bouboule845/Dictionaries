records = [
    {'name': 'Bob', 'title': 'manager', 'salary': 50000},
    {'name': 'Alice', 'title': 'developer', 'salary': 60000},
    {'name': 'David', 'title': 'developer', 'salary': 65000}
]

# Step 1: Create empty dictionaries
salary_totals = {}
title_counts = {}

# Step 2: Loop through the records to collect totals and counts
for record in records:
    title = record['title']
    salary = record['salary']
    
    if title in salary_totals:
        salary_totals[title] += salary
        title_counts[title] += 1
    else:
        salary_totals[title] = salary
        title_counts[title] = 1

# Step 3: Calculate the averages
average_salaries = {}

for title in salary_totals:
    average = salary_totals[title] / title_counts[title]
    average_salaries[title] = round(average)

# Step 4: Print the result
print(average_salaries)