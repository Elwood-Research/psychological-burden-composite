# Manuscript: Psychological Burden Composite Study

This directory contains the final manuscript for the study "The Psychological Burden Composite: Socioeconomic and Nutritional Determinants in the Aging U.S. Population".

## Files
- `manuscript.tex`: The LaTeX source file.
- `manuscript.pdf`: The compiled PDF of the manuscript.
- `references.bib`: BibTeX file (linked from `01-literature/`).

## Compilation
The manuscript was compiled using `pdflatex` and `bibtex` with the following sequence:
1. `pdflatex manuscript.tex`
2. `bibtex manuscript`
3. `pdflatex manuscript.tex`
4. `pdflatex manuscript.tex`

## Requirements Met
- APA formatting.
- No raw NHANES variable names.
- 3 tables and 3 figures included.
- Detailed discussion of geographic limitations.
- Target length of 8-10 pages achieved.
