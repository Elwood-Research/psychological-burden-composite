# Research Plan: Psychological Burden Composite Index Analysis

## 1. Hypotheses
Based on the literature review, this study tests the following hypotheses regarding the newly defined "Psychological Burden Index" (PBI):

1.  **Socioeconomic Gradient**: Higher household income (measured by the Poverty Income Ratio, PIR) will be significantly associated with a lower Psychological Burden Index. 
2.  **Food Security Impact**: Participants experiencing higher levels of food insecurity (higher `FSDHH` scores) will exhibit significantly higher psychological burden compared to food-secure individuals.
3.  **Nutritional Moderation**: Higher dietary quality, specifically higher intake of key nutrients such as dietary protein and Vitamin C, will be associated with a lower psychological burden, even after adjusting for socioeconomic status.
4.  **Clustering of Symptoms**: Mental health symptoms, sleep disturbances, and cognitive complaints will highly correlate, justifying the creation of a unified composite index.

## 2. Variable Selection (NHANES 2013-2014 Cycle H)

### A. Composite Index Components (Psychological Burden)
These variables will be used in the Principal Component Analysis (PCA) to create the index.
*   **Mental Health (DPQ_H)**: `DPQ010` to `DPQ090` (9 items of the PHQ-9 depression screener).
*   **Sleep Health (SLQ_H)**: `SLD010H` (Typical sleep duration) and `SLQ050` (Reported trouble sleeping).
*   **Cognitive Function (CFQ_H)**: `CFDDS` (Digit Symbol Coding - processing speed), `CFDAST` (Animal Fluency - executive function), and `CFDCSR` (CERAD Delayed Recall - memory). *Note: Cognitive tests are limited to participants aged 60+.*
*   **Current Health (HSQ_H)**: `HSD010` (Self-reported general health condition).

### B. Independent Variables (Income and Nutrition)
*   **Income (DEMO_H)**: `INDFMPIR` (Ratio of family income to poverty).
*   **Food Security (FSQ_H)**: `FSDHH` (Household food security category).
*   **Nutrition (DR1TOT_H)**: `DR1TKCAL` (Energy), `DR1TPROT` (Protein), `DR1TVC` (Vitamin C), and `DR1TDFIE` (Fiber).

### C. Covariates (Adjustment Variables)
*   **Demographics (DEMO_H)**: `RIDAGEYR` (Age), `RIAGENDR` (Gender), and `RIDRETH3` (Race/Hispanic origin).

## 3. Statistical Method: PCA Approach
To create the Psychological Burden Index, we will use **Principal Component Analysis (PCA)**:
1.  **Inversion and Standardization**: 
    *   Variables where higher values indicate *better* outcomes (e.g., sleep duration, cognitive test scores) will be inverted so that higher scores consistently reflect *higher burden*.
    *   All variables will be standardized (Z-scores) to have a mean of 0 and standard deviation of 1.
2.  **Dimensionality Reduction**: 
    *   PCA will be applied to the set of indicators.
    *   We will extract the first principal component (PC1), which accounts for the maximum shared variance among the mental, sleep, cognitive, and health indicators.
3.  **Validation**:
    *   Factor loadings will be inspected to ensure all domains contribute meaningfully to the index (loadings > 0.3).
    *   The resulting score will be used as a continuous dependent variable in subsequent models.

## 4. Model Specification
The association between psychological burden and predictors will be analyzed using **Multiple Linear Regression**:

*   **Model 1 (Income)**: `PBI ~ INDFMPIR + Age + Gender + Race`
*   **Model 2 (Food Security)**: `PBI ~ FSDHH + Age + Gender + Race`
*   **Model 3 (Nutrition)**: `PBI ~ Nutrients (Protein, Vit C, Fiber) + Total Energy + Age + Gender + Race`
*   **Model 4 (Full Model)**: `PBI ~ INDFMPIR + FSDHH + Nutrients + Age + Gender + Race`

All models will account for the NHANES complex survey design (weights, strata, and clusters). Outliers will be screened using Z-score > 4 and excluded from the analytic sample. Categorical levels with <5% membership will be collapsed or excluded.
