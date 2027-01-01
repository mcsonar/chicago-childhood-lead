
Hypothesis & Purpose:
This study investigated how socioeconomic predictors compare to physical measures in projecting childhood lead poisoning rates across Chicago's 77 neighborhoods. It was hypothesized that the rate of children in Chicago contracting lead poisoning would be a complex, but possibly predictable variable in low-income and underserved neighborhoods where housing is infrequently updated and there is lessened awareness of the health hazards presented to families living amongst older infrastructure.

Procedure:
Using publicly available municipal datasets across all 77 Chicago community areas, childhood elevated blood lead rates (2023-2024) were evaluated against poverty rate, economic hardship index, rent burden, and median building construction year (2020-2024) via Pearson correlation, bivariate linear regression, and multivariable Ordinary Least Squares (OLS) regression, followed by a verification using VIF and HC3 standard error analysis within JupyterLite using Python 3. 

Conclusion:
While unadjusted OLS initially flagged poverty rate as most indicative, HC3 outlier-robust diagnostics revealed that median construction year remained significant (p = 0.008) as poverty rate attenuated from p = <0.001 to p = 0.117. Overall, the multivariable model explained 57.8% of the variance in childhood lead prevalence (R² = 0.578, p < 0.001), with standardized residual analysis (|z| > 1.5) identifying positive outliers in Englewood and West Ridge alongside negative residuals in Riverdale and McKinley Park. These outliers highlight how unaccounted for physical hazards, disparities in pediatric screening access, and health education reflect socioeconomic gaps. Consequently, effective public health interventions must pair targeted economic assistance and health education with housing remediation and community testing to alleviate these burdens.

Chicago Health Atlas. (2023-2024). Childhood lead poisoning (for Chicago Environmental
Justice index). [Data set]. https://chicagohealthatlas.org/indicators/CHAFRCN?topic=childhood-lead-poisoning-for-chicago-environmental-justice-index

Chicago Health Atlas. (2020-2024). Hardship Index [Data set]. 
https://chicagohealthatlas.org/indicators/HDX?topic=hardship-index

Chicago Health Atlas. (2020-2024). Poverty rate [Data set]. 
https://chicagohealthatlas.org/indicators/POV

Chicago Health Atlas. (2020-2024). Rent-burdened [Data set]. 
https://chicagohealthatlas.org/indicators/RBU?topic=rent-burdened

Civic Data Atlas. (2020-2024). Median year built by community area — Chicago. 
https://civicdataatlas.org/chicago/heatmap-neighborhoods/median-year-built/
