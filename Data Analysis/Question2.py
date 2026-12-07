import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

""""
#Question 2 
  Method
    #Filter the violations based on both gender and traffic violations. Plot the count of each violation over 500 for each gender and then filter by jurisdiction
  Metrics
    #Violation counts by gender, category, and jurisdiction
    #Percentage distribution of violation types within each gender and location
    #Chi-square
  Tools
    #Pandas, NumPy, Matplotlib
  Plot
    #Stacked bar charts for violation types by gender
 """

# Find the CSV from this script's location so it runs from any folder.
path = "../Data/export.csv"

# Load only the columns we need.
df = pd.read_csv(path, usecols=["Violation Description", "Gender", "Court"])

# Keep only male and female drivers 
df = df[df["Gender"].isin(["M", "F"])]

# Keep only violation types with more than 500 tickets.
counts = df["Violation Description"].value_counts()
df = df[df["Violation Description"].isin(counts[counts > 500].index)]

# Sort each ticket into an area of New York using the Court column.
df["Area"] = "Rest of State"
df.loc[df["Court"].str.contains("Nassau|Suffolk", na=False), "Area"] = "Long Island"
df.loc[df["Court"].str.contains("TVB", na=False), "Area"] = "New York City"

# The 10 most common violations 
top10 = df["Violation Description"].value_counts().index[:10]

# Run the same analysis statewide and for each area.
fig, axes = plt.subplots(1, 4, figsize=(16, 9), sharey=True)
groups = ["All of NY", "New York City", "Long Island", "Rest of State"]

for ax, name in zip(axes, groups):
    # Use all the data for "All of NY", otherwise only that area's tickets.
    data = df if name == "All of NY" else df[df["Area"] == name]

    # Count table: rows = violation type, columns = gender.
    table = pd.crosstab(data["Violation Description"], data["Gender"])

    # Chi-square test: is violation type related to gender? (p < 0.05 means yes)
    chi2, p, dof, expected = chi2_contingency(table)
    # Cramer's V: how strong the relationship is (0 = none, 1 = perfect).
    v = np.sqrt(chi2 / table.to_numpy().sum())
    print(f"{name}: chi2 = {chi2:.0f}, p = {p:.3g}, Cramer's V = {v:.3f}")

    # Percent of each gender's tickets that fall in each violation type.
    percent = table / table.sum() * 100
    plot_data = percent.reindex(top10).fillna(0).T  # bars = genders, sections = violations
    plot_data["OTHER"] = 100 - plot_data.sum(axis=1)  # the rest, so each bar adds to 100%

    # Stacked bar chart for this group.
    plot_data.plot(kind="bar", stacked=True, ax=ax, legend=False, edgecolor="k",
                   color=list(plt.cm.tab10.colors) + ["lightgray"])
    ax.set_title(name)
    ax.set_xlabel("Gender")
    ax.set_xticklabels(["Female", "Male"], rotation=0)

# Labels and one shared legend.
axes[0].set_ylabel("Gender's Tickets (%)")
handles, labels = axes[0].get_legend_handles_labels()
# Put the legend underneath the charts in 3 columns so it fits in the window.
fig.legend(handles, labels, title="Violation Type", loc="lower center", ncol=3, fontsize=9)
fig.suptitle("Top 10 Violation Types by Gender In New York")
# rect leaves the bottom 16% of the window empty for the legend.
plt.tight_layout(rect=[0, 0.16, 1, 1])
plt.show()