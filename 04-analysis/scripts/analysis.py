import pandas as pd
import numpy as np
import scipy.stats as stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import os
import warnings

warnings.filterwarnings('ignore')

# Set paths
DATA_DIR = "Processed Data/Data/"
STUDY_DIR = "studies/psychological-burden-composite-2026-02-03/04-analysis/"
OUTPUT_DIR = os.path.join(STUDY_DIR, "outputs/")
FIGURE_DIR = os.path.join(OUTPUT_DIR, "figures/")
TABLE_DIR = os.path.join(OUTPUT_DIR, "tables/")

# Ensure output directories exist
os.makedirs(FIGURE_DIR, exist_ok=True)
os.makedirs(TABLE_DIR, exist_ok=True)

print("Loading datasets...")
datasets = {
    "DEMO_H": pd.read_csv(os.path.join(DATA_DIR, "DEMO_H.csv")),
    "DPQ_H": pd.read_csv(os.path.join(DATA_DIR, "DPQ_H.csv")),
    "HSQ_H": pd.read_csv(os.path.join(DATA_DIR, "HSQ_H.csv")),
    "SLQ_H": pd.read_csv(os.path.join(DATA_DIR, "SLQ_H.csv")),
    "CFQ_H": pd.read_csv(os.path.join(DATA_DIR, "CFQ_H.csv")),
    "FSQ_H": pd.read_csv(os.path.join(DATA_DIR, "FSQ_H.csv")),
    "INQ_H": pd.read_csv(os.path.join(DATA_DIR, "INQ_H.csv")),
    "DR1TOT_H": pd.read_csv(os.path.join(DATA_DIR, "DR1TOT_H.csv"))
}

# Merge datasets on SEQN
print("Merging datasets...")
df = datasets["DEMO_H"]
for name in ["DPQ_H", "HSQ_H", "SLQ_H", "CFQ_H", "FSQ_H", "INQ_H", "DR1TOT_H"]:
    df = pd.merge(df, datasets[name], on="SEQN", how="left")

# Initial count
n_total = len(df)

# Filter for adults (Age 60+)
print("Filtering for Age 60+...")
df = df[df['RIDAGEYR'] >= 60].copy()
n_age = len(df)

# Create variables
print("Creating variables...")
# PHQ-9 Total
dpq_cols = ['DPQ010', 'DPQ020', 'DPQ030', 'DPQ040', 'DPQ050', 'DPQ060', 'DPQ070', 'DPQ080', 'DPQ090']
for col in dpq_cols:
    df.loc[df[col] > 3, col] = np.nan
df['phq9_total'] = df[dpq_cols].sum(axis=1)
df.loc[df[dpq_cols].isnull().all(axis=1), 'phq9_total'] = np.nan

# HSQ010: General health (1=Excellent, 5=Poor)
df.loc[df['HSD010'] > 5, 'HSD010'] = np.nan

# SLD010H: Sleep hours
df.loc[df['SLD010H'] > 12, 'SLD010H'] = np.nan

# Cognition Score
cfq_vars = ['CFDCST1', 'CFDCST2', 'CFDCST3', 'CFDCSR', 'CFDAST', 'CFDDS']
cognition_df = df[cfq_vars].copy()
# Standardize each test first
scaler = StandardScaler()
cognition_std = scaler.fit_transform(cognition_df)
# Take mean of standardized scores (ignoring NaNs)
df['cognition_score'] = np.nanmean(cognition_std, axis=1)

# PBI Components
# Note: HSQ060 was dropped from NHANES 2013-2014 public release.
pbi_components = ['phq9_total', 'HSD010', 'SLD010H', 'cognition_score']

# Handle missing values: listwise deletion for PBI components
df = df.dropna(subset=pbi_components)
n_pbi_complete = len(df)

# PCA for PBI
# Burden: High PHQ, High HSQ010, Low Sleep, Low Cognition
df_pbi = df[pbi_components].copy()
df_pbi['SLD010H_inv'] = -df_pbi['SLD010H']
df_pbi['cognition_score_inv'] = -df_pbi['cognition_score']

pbi_input_vars = ['phq9_total', 'HSD010', 'SLD010H_inv', 'cognition_score_inv']
df_pbi_std = scaler.fit_transform(df_pbi[pbi_input_vars])

pca = PCA(n_components=1)
df['PBI'] = pca.fit_transform(df_pbi_std)

# Clean other variables
df.loc[df['FSDHH'] > 4, 'FSDHH'] = np.nan

# Categorical variables exclusion (<5% membership)
print("Filtering categorical variables...")
cat_vars = ['RIAGENDR', 'RIDRETH3', 'FSDHH']
for var in cat_vars:
    df = df.dropna(subset=[var])
    counts = df[var].value_counts(normalize=True)
    small_levels = counts[counts < 0.05].index
    if not small_levels.empty:
        df = df[~df[var].isin(small_levels)]

n_cat_filtered = len(df)

# Outlier removal: |z| > 4
print("Removing outliers...")
continuous_vars = ['PBI', 'INDFMPIR', 'DR1TKCAL', 'DR1TPROT', 'DR1TFOLA']
df = df.dropna(subset=continuous_vars)
for var in continuous_vars:
    z = np.abs(stats.zscore(df[var]))
    df = df[z <= 4]

n_final = len(df)

# Factorize categorical variables
df['Gender'] = df['RIAGENDR'].map({1: 'Male', 2: 'Female'})
df['Race'] = df['RIDRETH3'].map({
    1: 'Mexican American',
    2: 'Other Hispanic',
    3: 'Non-Hispanic White',
    4: 'Non-Hispanic Black',
    6: 'Non-Hispanic Asian',
    7: 'Other/Multi-racial'
})
df['FoodSecurity'] = df['FSDHH'].map({
    1: 'Full Food Security',
    2: 'Marginal Food Security',
    3: 'Low Food Security',
    4: 'Very Low Food Security'
})

# Regression
print("Running regression...")
formula = 'PBI ~ INDFMPIR + C(FoodSecurity, Treatment("Full Food Security")) + DR1TKCAL + DR1TPROT + DR1TFOLA + RIDAGEYR + C(Gender) + C(Race, Treatment("Non-Hispanic White"))'
weights = df['WTMEC2YR']
model = smf.wls(formula, data=df, weights=weights)
# Use cluster robust standard errors by Stratum
results = model.fit(cov_type='cluster', cov_kwds={'groups': df['SDMVSTRA']})

# Outputs
print("Generating outputs...")
rename_map = {
    'Intercept': 'Intercept',
    'INDFMPIR': 'Income (PIR)',
    'C(FoodSecurity, Treatment("Full Food Security"))[T.Low Food Security]': 'Low Food Security',
    'C(FoodSecurity, Treatment("Full Food Security"))[T.Marginal Food Security]': 'Marginal Food Security',
    'C(FoodSecurity, Treatment("Full Food Security"))[T.Very Low Food Security]': 'Very Low Food Security',
    'DR1TKCAL': 'Energy Intake (kcal)',
    'DR1TPROT': 'Protein Intake (g)',
    'DR1TFOLA': 'Folate Intake (mcg)',
    'RIDAGEYR': 'Age (years)',
    'C(Gender)[T.Male]': 'Gender (Male)',
    'C(Race, Treatment("Non-Hispanic White"))[T.Mexican American]': 'Race (Mexican American)',
    'C(Race, Treatment("Non-Hispanic White"))[T.Non-Hispanic Black]': 'Race (Non-Hispanic Black)',
    'C(Race, Treatment("Non-Hispanic White"))[T.Non-Hispanic Asian]': 'Race (Non-Hispanic Asian)',
    'C(Race, Treatment("Non-Hispanic White"))[T.Other Hispanic]': 'Race (Other Hispanic)',
    'C(Race, Treatment("Non-Hispanic White"))[T.Other/Multi-racial]': 'Race (Other/Multi-racial)'
}

summary_df = results.summary2().tables[1]
summary_df.index = [rename_map.get(i, i) for i in summary_df.index]
with open(os.path.join(TABLE_DIR, "regression_results.tex"), "w") as f:
    f.write(summary_df.to_latex())

desc_vars = ['PBI', 'INDFMPIR', 'DR1TKCAL', 'DR1TPROT', 'DR1TFOLA', 'RIDAGEYR']
desc_stats = df[desc_vars].describe().transpose()[['mean', 'std', 'min', 'max']]
desc_stats.index = ['Psychological Burden Index', 'Income (PIR)', 'Energy Intake (kcal)', 'Protein Intake (g)', 'Folate Intake (mcg)', 'Age (years)']
with open(os.path.join(TABLE_DIR, "descriptive_stats.tex"), "w") as f:
    f.write(desc_stats.to_latex())

# Figures
plt.figure(figsize=(10, 8))
steps = [
    f"Initial NHANES 2013-2014 Sample\n(n={n_total:,})",
    f"Adults (Age 60+)\n(n={n_age:,})",
    f"Complete PBI Components\n(n={n_pbi_complete:,})",
    f"Category Membership >5%\n(n={n_cat_filtered:,})",
    f"Final Analytic Sample\n(Outliers Removed |z|>4)\n(n={n_final:,})"
]
for i, step in enumerate(steps):
    plt.text(0.5, 0.9 - i*0.2, step, ha='center', va='center', size=12, bbox=dict(boxstyle='round', facecolor='white', edgecolor='black'))
    if i < len(steps) - 1:
        plt.arrow(0.5, 0.82 - i*0.2, 0, -0.1, head_width=0.02, head_length=0.02, fc='black', ec='black')
plt.axis('off')
plt.title("STROBE Flow Diagram", size=15)
plt.tight_layout()
plt.savefig(os.path.join(FIGURE_DIR, "strobe_flow.png"), dpi=300)
plt.close()

plt.figure(figsize=(10, 6))
sns.histplot(df['PBI'], kde=True, color='skyblue')
plt.xlabel('Psychological Burden Index (PBI)', size=12)
plt.ylabel('Frequency', size=12)
plt.title('Distribution of Psychological Burden Index', size=14)
plt.savefig(os.path.join(FIGURE_DIR, "pbi_distribution.png"), dpi=300)
plt.close()

df['AgeGroup'] = pd.cut(df['RIDAGEYR'], bins=[60, 65, 70, 75, 100], labels=['60-64', '65-69', '70-74', '75+'], include_lowest=True)
# Handle duplicate edges in qcut due to top-coding
try:
    df['IncomeQuintile'] = pd.qcut(df['INDFMPIR'], q=5, labels=['Q1 (Low)', 'Q2', 'Q3', 'Q4', 'Q5 (High)'])
except ValueError:
    # If qcut fails, use rank-based quintiles
    df['IncomeQuintile'] = pd.qcut(df['INDFMPIR'].rank(method='first'), q=5, labels=['Q1 (Low)', 'Q2', 'Q3', 'Q4', 'Q5 (High)'])
pivot_table = df.pivot_table(values='PBI', index='AgeGroup', columns='IncomeQuintile', aggfunc='mean')
plt.figure(figsize=(12, 8))
sns.heatmap(pivot_table, annot=True, cmap='RdYlGn_r', fmt=".2f", cbar_kws={'label': 'Mean PBI (Higher = More Burden)'})
plt.title('Mean PBI by Age Group and Income Quintile', size=14)
plt.xlabel('Income Quintile (PIR)', size=12)
plt.ylabel('Age Group (Years)', size=12)
plt.savefig(os.path.join(FIGURE_DIR, "pbi_heatmap.png"), dpi=300)
plt.close()

# Generate Results Summary
with open(os.path.join(STUDY_DIR, "results_summary.md"), "w") as f:
    f.write("# Analysis Results Summary\n\n")
    f.write(f"Final analytic sample size: n = {n_final}\n\n")
    f.write("## Key Findings\n")
    f.write("The linear regression model explored the relationship between socioeconomic factors, nutrients, and the Psychological Burden Index (PBI).\n\n")
    f.write("### Model Summary\n")
    f.write(f"R-squared: {results.rsquared:.4f}\n")
    f.write(f"Adjusted R-squared: {results.rsquared_adj:.4f}\n\n")
    f.write("### Significant Predictors\n")
    for idx, row in summary_df.iterrows():
        if row['P>|z|'] < 0.05:
            f.write(f"- **{idx}**: Coeff = {row['Coef.']:.4f}, p = {row['P>|z|']:.4f}\n")

print("Analysis complete.")
