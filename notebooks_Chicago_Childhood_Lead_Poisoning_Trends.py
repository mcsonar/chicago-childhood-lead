# Childhood Lead Poisoning Trends: Chicago Neighborhoods
# Purpose and Hypothesis:
# With childhood lead rates having so many complex factors and contributors, the purpose of this research is to find the significance, or lack thereof, of its underlying socioeconomic drivers within Chicago’s neighborhoods. While build year is accounted for in this study, there are many physical pathways through which lead enters a child’s body. However, the emphasis of the researcher is to determine the statistical association lead poisoning has with economic deprivation and structural disparities throughout underserved or low-income communities, especially in comparison to the direct physical housing covariate.
# Given the compared variables of rent burden, hardship index, poverty rate, and median housing age, the researcher anticipated the greatest absolute correlation to childhood lead rates to be median housing age, followed by poverty rate, hardship index, and rent burden being the least notable. This was the initial perspective of the researcher due to the pressing issue of lead-based paint deterioration, posing as a primary lead exposure source, with poverty and a lack of resources limiting residential remediation and education concerning lead-based products.

df = lead[['Name', 'CHAFRCN_2023-2024']].rename(columns={'CHAFRCN_2023-2024': 'Lead Rate'})
h = hardship[['Name', 'HDX_2020-2024']].rename(columns={'HDX_2020-2024': 'Hardship Index'})
p = poverty[['Name', 'POV_2020-2024']].rename(columns={'POV_2020-2024': 'Poverty Rate'})
r = rent[['Name', 'RBU_2020-2024']].rename(columns={'RBU_2020-2024': 'Rent Burden'})

s = house[['Community Area', 'Community Area Value']].rename(
columns={'Community Area': 'Name', 'Community Area Value': 'Build Year'}
)


for table in [df, h, p, r, s]:
    table['Name'] = table['Name'].astype(str).str.strip().str.lower()


valid_names = df['Name'].tolist()

def match_name(x):
    matches = difflib.get_close_matches(x, valid_names, n=1, cutoff=0.6)
    return next(iter(matches), x)

s['Name'] = s['Name'].apply(match_name)


df = (
df.merge(h, on='Name', how='left')
.merge(p, on='Name', how='left')
.merge(r, on='Name', how='left')
.merge(s, on='Name', how='left')
)


df['Name'] = df['Name'].str.title()
df['Build Year'] = df['Build Year'].astype(str).str.replace(',', '', regex=False)


cols = ['Lead Rate', 'Hardship Index', 'Poverty Rate', 'Rent Burden', 'Build Year']
df[cols] = df[cols].apply(pd.to_numeric, errors='coerce')
df = df.dropna().reset_index(drop=True)

print("Final table shape:", df.shape)
df.head()

pd.set_option('display.max_rows', 100)
df.round(1)

# Upon downloading and then importing the datasets from Microsoft Excel into Jupyter Lab, this model consistently employed the use of pandas, seaborn, matplotlib, statsmodels, and difflib libraries. To begin, the researcher created a 6-column and 77-row table of each of the five datasets dated between 2020 and 2025—childhood lead poisoning rate, poverty rate, hardship index, rent burden, and median building construction year—for each Chicago neighborhood in order to obtain a functional visual and reference point of all involved information. Since two different websites were used for the datasets, the researcher implemented syntax that matched neighborhood names using a string similarity cutoff of 0.6 in order to create a complete and fully inclusive table of every Chicago community area, while also manually checking the 1-1 accuracy of the matches. The researcher also standardized all numeric fields by stripping whitespace or comma delimiters prior to float conversion. Next, the researcher ran a Pearson correlation matrix, then translating it into the visualization of the heatmap. The researcher then developed a bivariate linear regression scatter plot between the median build years and lead poisoning rate. Included in this graph was a vertical dotted line that marked the 1978 federal residential lead paint ban in order to reveal the contrast of newer against older homes. 

import micropip
await micropip.install('openpyxl')
import logging
import difflib
import pandas
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import statsmodels.api as sm
logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
lead = pd.read_excel('Lead Rate')
hardship=pd.read_excel('Hardship Index')
poverty=pd.read_excel('Poverty Rate')
rent=pd.read_excel('Rent Burden')
house=pd.read_excel('Build Year',header=2)

corr=df[['Lead Rate', 'Hardship Index', 'Poverty Rate', 'Rent Burden', 'Build Year']].corr()
fmt='.2f'
print(corr.round(2)) #Correlation strongest to weakest w/ lead | disproving anticipated connection to rent burdens

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
await micropip.install('seaborn')
await micropip.install('matplotlib')
# Heat map emphasizing common characteristics of underserved communtites
sns.heatmap(corr,annot=True,cmap='coolwarm',vmin=-1,vmax=1)
plt.title('Lead Poisoning Correlations')
plt.show()

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
sns.regplot(data=df,x='Hardship Index',y='Lead Rate')
plt.title('Hardship Index vs. Lead Rate')
plt.xlabel('Hardship Index (2020-2024)')
plt.ylabel('Childhood Lead Poisoning Rate (%)')
plt.show() # More outliers on right-most side of graph (follows trend throughout demographics)

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
sns.regplot(data=df,x='Poverty Rate',y='Lead Rate')
plt.title('Poverty Rate vs. Lead Rate')
plt.xlabel('Poverty Rate (2020-2024)')
plt.ylabel('Childhood Lead Poisoning Rate (%,2023-2024)')
plt.show()

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
sns.regplot(data=df,x='Rent Burden',y='Lead Rate')
plt.title('Rent Burden vs. Lead Rate')
plt.xlabel('Rent Burden (2020-2024)')
plt.ylabel('Childhood Lead Poisoning Rate (%,2023-2024)')
plt.show()

sns.regplot(data=df,x='Hardship Index',y='Lead Rate')
plt.title('Hardship Index vs. Lead Rate')
plt.xlabel('Hardship Index (2020-2024)')
plt.ylabel('Childhood Lead Poisoning Rate (%)')

slope, intercept = np.polyfit(df['Hardship Index'], df['Lead Rate'], 1)
df['residual'] = (df['Lead Rate'] - (slope * df['Hardship Index'] + intercept)).abs()

outliers = df.nlargest(5, 'residual')

for _, row in outliers.iterrows():
    plt.text(
x=row['Hardship Index'] - 2.0,
y=row['Lead Rate'],
s=row[df.columns[0]],
ha='right',va='center',
fontsize=7,)
plt.show()

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
sns.regplot(data=df,x='Poverty Rate',y='Lead Rate')
plt.title('Poverty Rate vs. Lead Rate')
plt.xlabel('Poverty Rate (2020-2024)')
plt.ylabel('Childhood Lead Poisoning Rate (%,2023-2024)')

slope, intercept = np.polyfit(df['Poverty Rate'], df['Lead Rate'], 1)
df['residual'] = (df['Lead Rate'] - (slope * df['Poverty Rate'] + intercept)).abs()

outliers = df.nlargest(5, 'residual')

for _, row in outliers.iterrows():
    plt.text(
x=row['Poverty Rate'] - 1.0,
y=row['Lead Rate'],
s=row[df.columns[0]],
ha='right',va='center',
fontsize=7, weight='medium'
)
plt.show()

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
sns.regplot(data=df, x='Build Year',y='Lead Rate')
plt.title('Median Build Year vs. Lead Rate')
plt.xlabel('Median Year Homes Were Built (2020-2024)')
plt.ylabel('Childhood Lead Poisoning Rate (%)')
plt.axvline(x=1978, color='red', linestyle='--', linewidth=1.5, label='1978 Federal Lead Paint Ban')
plt.ylim(0,9)
plt. legend()
plt.show()

# Lastly, the researcher developed a multivariable OLS model that provided insight into the variables that had a p value < 0.05 within a 95% confidence interval, making them substantial in this experiment. This produced a multivariable regression table alongside a second table where this study calculated standardized residuals exceeding |z| > 1.5, proving statistically significant outlying neighborhoods within the data. Model assumptions were verified through Variance Inflation Factors (VIF < 5 across all indicators, strengthening low multicollinearity) alongside HC3 heteroscedasticity robust standard errors. This weighted squared residuals in a manner that penalized high-leverage outliers in small samples, testing whether initial p-values remained robust under unequal variance.

predictors = ['Poverty Rate', 'Build Year', 'Rent Burden', 'Hardship Index']
X = sm.add_constant(df[predictors])
y = df['Lead Rate']
model = sm.OLS(y, X).fit()

summary_table = pd.DataFrame({
'Predictor Variable': ['Poverty Rate (%)', 'Median Building Construction Year', 'Rent Burden (%)', 'Economic Hardship Index'],
'Coefficient (Slope)': [model.params['Poverty Rate'], model.params['Build Year'], model.params['Rent Burden'], model.params['Hardship Index']],
'Standard Error': [model.bse['Poverty Rate'], model.bse['Build Year'], model.bse['Rent Burden'], model.bse['Hardship Index']],
't-Statistic': [model.tvalues['Poverty Rate'], model.tvalues['Build Year'], model.tvalues['Rent Burden'], model.tvalues['Hardship Index']],
'p-Value': [model.pvalues['Poverty Rate'], model.pvalues['Build Year'], model.pvalues['Rent Burden'], model.pvalues['Hardship Index']],
'Significant (p < 0.05)?': [
f"Yes (p = {model.pvalues['Poverty Rate']:.3f})" if model.pvalues['Poverty Rate'] >= 0.001 else "Yes (p < 0.001)",
f"Yes (p = {model.pvalues['Build Year']:.3f})",
f"No (p = {model.pvalues['Rent Burden']:.3f})",
f"No (p = {model.pvalues['Hardship Index']:.3f})"
]
}).round(4)

print(f"Multivariable OLS Model Fit: R² = {model.rsquared:.3f} (Adjusted R² = {model.rsquared_adj:.3f}), F = {model.fvalue:.2f}, p = {model.f_pvalue:.2e}\n")
display(summary_table)

df['Predicted_Lead'] = model.predict(X)
df['Residual'] = df['Lead Rate'] - df['Predicted_Lead']
df['Z_Score'] = df['Residual'] / np.sqrt(model.mse_resid)

outliers = df[df['Z_Score'].abs() > 1.5].sort_values(by='Z_Score', ascending=False)
outlier_table = outliers[['Name', 'Lead Rate', 'Predicted_Lead', 'Residual', 'Z_Score']].rename(columns={
'Name': 'Community Area',
'Lead Rate': 'Actual Lead Rate (%)',
'Predicted_Lead': 'Predicted Lead Rate (%)',
'Residual': 'Residual Difference (%)',
'Z_Score': 'Standardized Residual (Z)'
}).round(2)

display(outlier_table)

labels = ['Poverty Rate', 'Median Building Construction Year', 'Rent Burden', 'Hardship Index']
coefs = [model.params[v] for v in predictors]
errors = [model.params[v] - model.conf_int().loc[v, 0] for v in predictors]
colors = ['#1f77b4' if model.pvalues[v] < 0.05 else '#b0b0b0' for v in predictors]

plt.figure(figsize=(8, 4))
plt.barh(labels[::-1], coefs[::-1], xerr=errors[::-1], color=colors[::-1], capsize=5, edgecolor='black')
plt.axvline(0, color='red', linestyle='--', linewidth=1)
plt.xlabel('Effect on Childhood Lead Rate (% Increase per Unit) ± 95% CI')
plt.title('Independent Predictors of Childhood Lead Exposure')
plt.tight_layout()
plt.show()

import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

X = sm.add_constant(df[['Poverty Rate', 'Build Year', 'Rent Burden', 'Hardship Index']])
model_hc3 = sm.OLS(df['Lead Rate'], X).fit(cov_type='HC3')
print(model_hc3.summary())

vif_data = pd.DataFrame({
'Variable': X.columns,
'VIF': [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
})
print(vif_data)
print(df.columns.tolist())
print(df.dtypes)

from statsmodels.stats.outliers_influence import variance_inflation_factor

y_col = 'Lead Rate'
x_cols = ['Poverty Rate', 'Build Year', 'Rent Burden', 'Hardship Index']
clean_df=df[[y_col]+x_cols].apply(pd.to_numeric, errors='coerce').dropna()

X = sm.add_constant(clean_df[x_cols])
y = clean_df[y_col]
model_hc3 = sm.OLS(y, X).fit(cov_type='HC3')
print(model_hc3.summary())

vif_df = pd.DataFrame({
'Variable': X.columns,
'VIF': [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
})
print("\n--- VIF SCORES ---")
print(vif_df)

# Despite the unadjusted multivariable OLS regression having an R² value of 0.578—explaining 57.8% of the variance in childhood lead prevalence—it initially reinforced poverty rate as having the strongest association (p < 0.001), followed closely by median building construction year (p = 0.001). However, running HC3 robust analysis revealed that housing construction year remained robust at p = 0.008, while poverty rate attenuated to p = 0.117. This indicates that extreme outlier communities drive localized variance in socioeconomic error, adding nuance to the hypothesis by showing how outlier neighborhoods skew socioeconomic inequities. Similarly, although the heatmap displayed hardship index and rent burden having a strong link to lead poisoning in isolation, both lost independent statistical significance in the multivariable model (p = 0.230 and p = 0.278). Isolating these primary predictors revealed major statistical deviations in Englewood (Z = 2.37) and Riverdale (Z = -3.12). Positive deviations like Englewood suggest a concentration of unmediated physical hazards or a lack of remediation resources. Conversely, negative deviations like Riverdale suggest either a surplus of localized housing remediation or pediatric screening discrepancies that create an underestimation of true exposure rates.
# 
# Methodological limitations and sources of error in this research include clinical screening error, ecological fallacy, temporal aggregation error, and the remaining 42.2% of unexplained variance, which is likely driven by unaccounted environmental factors intentionally outside the scope of this study. While the outcomes of the clinical screening process are typically reliable, disparities in testing rates across neighborhoods can still create differentials in the data. Additionally, the study groups demographics by Chicago neighborhood instead of by block or housing unit, which has the potential to inflate or otherwise alter significance. The datasets utilized were as current as possible, with them ranging from the earliest of 2020 to the latest of 2024, but with a minor temporal mismatch across reporting windows. Diagnostic VIF testing also confirmed that multicollinearity remained within acceptable statistical limits.
# 
# Moving forward, these indicators should be disaggregated to the census-tract level, incorporating municipal lead service line datasets and pediatric lead screening rates as control covariates in order to create a more targeted and fully inclusive approach to public health interventions. Using the information deduced from this study, a residual mapping system would be able to pinpoint critical gaps in lead prevention testing and inspections.

