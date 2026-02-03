# Literature Review: Psychological Burden as a Composite Construct in Public Health

## Overview
Psychological burden is increasingly recognized as a multidimensional construct that encompasses mental health symptoms, cognitive performance, physical comorbidities, and socioeconomic stressors. In the context of the National Health and Nutrition Examination Survey (NHANES), researchers have examined these domains extensively, though often in isolation. This review synthesizes findings across mental health, physical health, resource availability, and nutrition to propose a method for a "Psychological Burden Composite Score."

## Synthesis of Findings

### Mental Health and Sleep
Mental health, primarily measured via the PHQ-9 (Patient Health Questionnaire-9), is a core component of psychological burden. Studies consistently show strong associations between depressive symptoms and sleep disturbances. Wen et al. (2024) demonstrated that sleep disorders and depression are highly comorbid in stroke survivors, while Bancovsky & Gileles-Hillel (2026) found significant associations between sleep latency, duration, and depressive symptoms in younger populations. Dong et al. (2020) further identified sleep quality as a key mediator between food insecurity and depressive symptoms.

### Cognition and Physical Health
Cognitive function, particularly processing speed and executive function, declines under conditions of high psychological stress. Shi et al. (2021) established a clear link between depressive symptoms and lower cognitive performance in older NHANES participants. Physical health comorbidities, such as metabolic syndrome and obesity, often cluster with psychological distress. Antwi (2024) and Zheng et al. (2025) highlighted the interplay between depression, BMI, and metabolic health, suggesting that physiological burden (e.g., allostatic load) and psychological burden are deeply intertwined.

### Resource Availability and Nutrition
Food security and income are primary drivers of psychological burden. Reeder et al. (2021) and Zuo & Yang (2025) documented that food insecurity is a potent predictor of depression and even suicidal ideation. Nutritional factors also play a role; Uwashimimana et al. (2024) showed that food insecurity predicts poor dietary quality, which in turn correlates with mental health outcomes. Specific nutrients, such as Vitamin C (Zheng et al., 2025) and dietary protein (Kong et al., 2023), have been found to moderate or mediate the relationship between stressors and depressive symptoms.

## Methodology for a Composite Score

To capture "Psychological Burden" as a unified construct, several statistical methods can be employed using NHANES data:

### 1. Principal Component Analysis (PCA)
PCA is the most recommended method for dimensionality reduction when the goal is to explain the maximum variance among a set of correlated variables.
- **Process**: Standardize all variables (Z-scores) to ensure equal weighting. Run PCA on PHQ-9 items, sleep duration/quality indicators, cognitive test scores (inverted), and food security scores.
- **Output**: The first principal component (PC1) typically represents the "common burden" shared across these domains.
- **Pros**: Reduces collinearity and provides a continuous score.

### 2. Standardized Sum (Cumulative Risk Index)
A simpler alternative used in "Allostatic Load" or "Cumulative Risk" research.
- **Process**: Dichotomize each domain into "high burden" vs. "low burden" based on clinical cut-offs (e.g., PHQ-9 $\ge$ 10, Food Insecurity = Marginal or worse). Sum the number of domains in which the participant falls into the "high burden" category.
- **Pros**: Highly interpretable and captures the "piling up" of stressors.

### 3. Factor Analysis (Latent Construct)
If the hypothesis is that "Psychological Burden" is a latent cause of the observed symptoms.
- **Process**: Use Exploratory or Confirmatory Factor Analysis to identify loadings.
- **Pros**: Accounts for measurement error and differentiates between unique and shared variance.

## Conclusion
A composite psychological burden score in NHANES should ideally integrate:
1. **Mental Health**: PHQ-9 Total Score.
2. **Sleep Health**: Sleep duration and trouble sleeping (SLQ variables).
3. **Cognition**: DSST or CERAD scores (standardized).
4. **Resource Stress**: Food Security Module (FSQ) and Income-to-Poverty Ratio (INDFMPIR).
5. **Nutrition**: Healthy Eating Index (HEI) or Dietary Inflammatory Index (DII).

By combining these using PCA or a standardized sum, researchers can better quantify the total impact of social and health disparities on the American population.
