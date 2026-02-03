# Detailed Statistical Methods: Psychological Burden Composite Index Analysis

This document outlines the rigorous statistical methods and procedures for the analysis of psychological burden using NHANES 2013-2014 (Cycle H) data.

## 1. Data Merging and Weighting
The analysis integrates data from multiple NHANES modules:
- **Demographics (DEMO_H)**: `RIDAGEYR`, `RIAGENDR`, `RIDRETH3`, `INDFMPIR`, `SDMVSTRA`, `SDMVPSU`, `WTMEC2YR`.
- **Mental Health (DPQ_H)**: PHQ-9 items (`DPQ010` to `DPQ090`).
- **Sleep Health (SLQ_H)**: `SLD010H`, `SLQ050`.
- **Cognitive Function (CFQ_H)**: `CFDDS`, `CFDAST`, `CFDCSR`.
- **Food Security (FSQ_H)**: `FSDHH`.
- **Dietary Data (DR1TOT_H)**: `DR1TKCAL`, `DR1TPROT`, `DR1TVC`, `DR1TDFIE`.

**Merging Strategy**: All datasets will be merged by the unique participant identifier `SEQN`.
**Weighting**: Since the core components of the Psychological Burden Index (PBI), specifically the Cognitive Function (CFQ) and Mental Health (DPQ) modules, were administered during the Mobile Examination Center (MEC) visit, the **MEC Examination Weights (`WTMEC2YR`)** will be used for all analyses to ensure population-level representativeness.

## 2. Analytic Sample and Missing Data
The study focuses on adults aged 60 and older, as the Cognitive Function Questionnaire (CFQ) was only administered to this age group in the 2013-2014 cycle.

**Handling Missing Data**:
- **Listwise Deletion**: Participants with missing data for any of the PHQ-9 components or other primary PBI indicators will be excluded from the PCA.
- **Covariates**: Listwise deletion will also be applied to models for participants missing key independent variables (PIR, Food Security) or covariates (Age, Gender, Race).

## 3. Outlier Detection and Screening
A strict outlier screening protocol will be implemented for all continuous variables:
- **Rule**: Observations with an absolute Z-score greater than 4 (|z| > 4) will be identified as extreme outliers.
- **Scope**: This applies to all PBI components (after standardization), the Poverty Income Ratio (PIR), and dietary nutrients (Energy, Protein, Vitamin C, Fiber).
- **Action**: Identified outliers will be removed from the analytic sample prior to modeling.

## 4. Construction of the Psychological Burden Index (PBI)
The PBI will be constructed using Principal Component Analysis (PCA):
1.  **Directionality Alignment**: Indicators where higher values represent better health (e.g., sleep duration, cognitive test scores, general health rating) will be inverted so that higher values consistently represent higher psychological burden.
2.  **Standardization**: All component variables will be standardized to a mean of 0 and a standard deviation of 1.
3.  **Dimensionality Reduction**: PCA will be performed on the standardized variables.
4.  **Extraction Criteria**: The first principal component (PC1) will be extracted if it meets the Kaiser criterion (eigenvalue > 1).
5.  **Score Calculation**: The PC1 score will be used as the continuous "Psychological Burden Index" for regression analysis.

## 5. Survey Design and Variance Estimation
To account for the complex, multistage, probability sampling design of NHANES, all statistical procedures will incorporate:
- **Strata**: `SDMVSTRA` (Masked Variance Unit Pseudo-Stratum).
- **PSU**: `SDMVPSU` (Masked Variance Unit Pseudo-Primary Sampling Unit).
- **Weights**: `WTMEC2YR`.
Variance estimation will be performed using Taylor Series Linearization.

## 6. STROBE Flow Diagram Planning
A STROBE flow diagram will be constructed to document the sample selection process. The planned exclusion steps are:
1.  **Initial NHANES 2013-2014 Sample**: Total participants (N).
2.  **Age Exclusion**: Remove participants aged < 60 years.
3.  **Missing PBI Components**: Remove participants missing PHQ-9, Sleep, or Cognitive data.
4.  **Missing Independent/Covariates**: Remove participants missing PIR, Food Security, or demographic data.
5.  **Outlier Removal**: Remove observations with |z| > 4 for continuous variables.
6.  **Final Analytic Sample**: Total participants included in the regression models.

## 7. Statistical Modeling
Multiple linear regression models will be used to examine the associations:
- **Categorical Variable Handling**: For categorical variables (e.g., Race, Food Security), levels with less than 5% membership will be collapsed into an "Other" category or excluded to ensure model stability.
- **Sensitivity Analysis**: Robustness checks will include models adjusting for total energy intake to ensure nutrient associations are independent of overall consumption.
