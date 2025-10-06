# SF Salaries Exercise

import pandas as pd

# 1. Read Salaries.csv as a DataFrame
sal = pd.read_csv('Salaries.csv')

# Convert BasePay and OvertimePay to numeric to avoid errors
sal['BasePay'] = pd.to_numeric(sal['BasePay'], errors='coerce')
sal['OvertimePay'] = pd.to_numeric(sal['OvertimePay'], errors='coerce')

# 2. Check the head of the DataFrame
print(sal.head())

# 3. Use .info() to find out how many entries there are
print(sal.info())

# 4. What is the average BasePay?
print(sal['BasePay'].mean())

# 5. What is the highest amount of OvertimePay in the dataset?
print(sal['OvertimePay'].max())

# 6. What is the job title of JOSEPH DRISCOLL?
print(sal[sal['EmployeeName'] == 'JOSEPH DRISCOLL']['JobTitle'])

# 7. How much does JOSEPH DRISCOLL make (including benefits)?
print(sal[sal['EmployeeName'] == 'JOSEPH DRISCOLL']['TotalPayBenefits'])

# 8. What is the name of the highest paid person (including benefits)?
print(sal[sal['TotalPayBenefits'] == sal['TotalPayBenefits'].max()]['EmployeeName'])

# 9. What is the name of the lowest paid person (including benefits)?
print(sal[sal['TotalPayBenefits'] == sal['TotalPayBenefits'].min()]['EmployeeName'])
# (You'll notice some people have negative pay — likely due to data errors or deductions.)

# 10. What was the average (mean) BasePay of all employees per year? (2011-2014)
print(sal.groupby('Year')['BasePay'].mean())

# 11. How many unique job titles are there?
print(sal['JobTitle'].nunique())

# 12. What are the top 5 most common jobs?
print(sal['JobTitle'].value_counts().head(5))

# 13. How many Job Titles were represented by only one person in 2013?
job_counts_2013 = sal[sal['Year'] == 2013]['JobTitle'].value_counts()
print(sum(job_counts_2013 == 1))

# 14. How many people have the word "Chief" in their job title? (case-insensitive)
def has_chief(title):
    return 'chief' in title.lower()

print(sum(sal['JobTitle'].apply(has_chief)))

# 15. Bonus: Is there a correlation between length of the Job Title string and Salary?
sal['title_len'] = sal['JobTitle'].apply(len)
print(sal[['title_len', 'TotalPayBenefits']].corr())
