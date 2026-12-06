
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

"""
# Question 3

How do age and traffic violations correlate across different days of the week?

Method:
 Take the total violations under each day of the week and seperate the per age violation count under each day.

Metrics: 
Number of violations by weekday and age
The percentage of each days violations by age group
The mean and median age by weekday
Weekday vs Weekend Comparison

Tools:
Pandas, Matplotlib, SciPy

Plot:
Multi-line chart of the ticket counts by age for weekdays
"""
# Step 1, create dataframe with needed columns
rel_path = "Data/export.csv"

def plot_from_df(df):
    ## Create a table with number of violations for each age on each day.
    age_day_counts = df.pivot_table(index='Age at Violation', columns='Violation Day of Week', aggfunc='size', fill_value=0)

    ## put the days in their normal order
    days = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY', 'SATURDAY', 'SUNDAY']
    age_day_counts = age_day_counts[days]

    #plot the number of violation by age for each day
    age_day_counts.plot(kind='line', figsize=(12, 7))

    plt.title('Traffic Violations by Age and Day of the Week')
    plt.xlabel('Age at Violation')
    plt.ylabel('Number of Violations')
    plt.legend(title='Day of the Week')
    plt.grid(True)
    plt.show()

    return age_day_counts
df=pd.read_csv(rel_path, usecols=[4, 5], header=0)

#Convert age values to numeric values
#Invalid or missing age valyes become NaN
df['Age at Violation'] = pd.to_numeric(df['Age at Violation'].astype(str).str.replace(',',''), errors='coerce')
#remove invalid ages
df = df.dropna(subset=['Age at Violation'])
filtered_df = df[(df['Age at Violation'] >= 16) & (df['Age at Violation'] <= 100)]

print(f"first five rows:\n{filtered_df.iloc[:5]}\nTotal rows: {len(filtered_df)}")

#generate age by day table and plot
age_day_counts = plot_from_df(filtered_df)

#count total violations for each day
day_counts = filtered_df['Violation Day of Week'].value_counts()
print("\nTotal Violations by Day:")
print(day_counts)

#calculate percentage of each days violations by age 
age_day_percentages = age_day_counts.div(age_day_counts.sum(axis=0), axis=1) * 100

#calculate mean and median age for each day
mean_age = filtered_df.groupby('Violation Day of Week')['Age at Violation'].mean()
median_age = filtered_df.groupby('Violation Day of Week')['Age at Violation'].median()

print("\nViolation counts by age an day of the week:")
print(age_day_counts)

print("\nPercentage of each days violations by age:")
print(age_day_percentages)

print("\nmean age by day:")
print(mean_age)

print("\nmedian age by day:")
print(median_age)
#compare weekday vs weekend
weekday = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY']
weekend = ['SATURDAY', 'SUNDAY']

weekday_violations = filtered_df[filtered_df['Violation Day of Week'].isin(weekday)].shape[0]
weekend_violations = filtered_df[filtered_df['Violation Day of Week'].isin(weekend)].shape[0]

print(f"\nTotal Weekday Violations: {weekday_violations}")
print(f"Total Weekend Violations: {weekend_violations}")

#create table comparing age counts for weekday vs weekend
age_weekday_weekend = pd.DataFrame({'Weekday': age_day_counts[['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY']].sum(axis=1), 'Weekend': age_day_counts[['SATURDAY', 'SUNDAY']].sum(axis=1)})
#Chi square test to compare age
chi_square, p_value, degrees_freedom, expected = chi2_contingency(age_weekday_weekend)
print("\nChi-square test comparing weekday vs weekend age")
print(f"Chi-square statistic: {chi_square}")
print(f"Degrees of Freedom: {degrees_freedom}")
print(f"p-value: {p_value}")