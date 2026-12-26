# Pearson r — Confidence Intervals

[**Live tool**](https://joostdewinter.github.io/pearson-r-ci/)  

Interactive tool to compute the exact confidence interval and p-value of a Pearson correlation coefficient *r*, to test whether two correlation coefficients differ significantly, and to find the sample size for a given statistical power. The page has two separate analyses, each for one or two correlations: the confidence interval and p-value of observed correlations, and the power analysis for assumed population correlations.

## One correlation
- **Exact interval:** inverts the exact sampling distribution of *r* for bivariate normal data (**Hotelling, 1953**). The lower limit is the population correlation for which a sample correlation of *r* or higher has probability α/2. The upper limit is the population correlation for which a sample correlation of *r* or lower has probability α/2.
- **Exact p-value:** compares *r* with a reference correlation, which is 0 or any other value. It is twice the smaller of the two tail probabilities of *r* if the population correlation equals the reference. It is below α if the reference lies outside the confidence interval.
- **Fisher z approximations:** shown in small gray type for comparison.

Example: `r = 0.42`, `N = 80`, `95%` → CI = **[0.2192, 0.5832]**. Compared with 0: p = **1.051 × 10⁻⁴**. Compared with 0.30: p = **2.310 × 10⁻¹**.

## Two correlations
For two independent samples, the tool gives an exact two-sided p-value for the difference between the two correlations.

- **Size of the difference:** D = (r1 − r2) / (1 − r1 r2), which equals tanh(artanh r1 − artanh r2). The figures show the exact distributions of r1, r2, and D. D is shown for population correlations of 0, which give the largest p-value. The shaded area is this p-value.
- **Exact p-value:** for a given common population correlation, the probability of a difference at least as large as the observed one is calculated from Hotelling's exact sampling distribution of both correlations. The common population correlation is unknown. The exact p-value is the largest probability over all its values. The largest value always occurs at a population correlation of 0. The proof is on the page, under Method. If the population correlations are equal, at most 5% of the differences are therefore significant at α = 0.05.
- **Fisher z test (approximation):** shown in small gray type for comparison.

Example: `r1 = 0.42`, `N1 = 80`, `r2 = 0.20`, `N2 = 100` → exact p = **1.084 × 10⁻¹**, Fisher z test p = 1.085 × 10⁻¹.

## Sample size for a given power
The power analysis gives the smallest sample size for 80%, 90%, 95%, or 99% power. Power is the probability of a significant result. The power analysis has its own input: the assumed population correlations, the significance level α of the two-sided test, and the power. A graph shows the exact power for sample sizes from 3 to 10,000.

- **One correlation:** the required N for detecting a correlation significantly different from 0. Example: population correlation 0.30, α = 0.05, 80% power → N = **84**.
- **Two correlations:** the required N2 for a fixed N1, the required N1 for a fixed N2, and the required N for equal sample sizes. Example: population correlations 0.50 and 0.30, α = 0.05, 80% power → N2 = **437** for N1 = 200, N1 = **254** for N2 = 300, and N1 = N2 = **276**.

## Accuracy
- **Exact interval:** the tail probabilities at the two limits were compared with a 25-digit evaluation of Hotelling's equation for N = 3 to 1,000,000 and *r* = −0.95 to 0.9999. The largest relative error was 1.1 × 10⁻¹². In simulations with 1,000,000 samples per condition (N = 5, 10, 20, 80 and population correlations of 0, 0.5, 0.9), the 95% interval contained the population correlation in 94.99% to 95.03% of samples.
- **Exact p-value of one correlation:** compared with separate code for 252 combinations of *r*, N, and the reference correlation. The largest difference was 1.7 × 10⁻¹³.
- **Exact p-value of the difference:** compared with separate code based on the t distribution for about 300 combinations of r1, N1, r2, and N2, with sample sizes from 3 to 10,000. The largest absolute difference was 3.8 × 10⁻¹². Simulations with 20,000,000 pairs of samples gave the same probabilities for population correlations from 0 to 1.00.
- **Statistical power:** compared with separate code for 280 combinations of correlations, sample sizes, α, and power. The largest difference was 1.2 × 10⁻¹¹.

## Version history
- **2.0 (2026):** exact confidence interval, sample sizes up to 1,000,000,000, exact p-values for one correlation and for the difference between two correlations, and the sample size for a given power.
- **1.0 (2025):** reported quantiles of the sampling distribution with the population correlation fixed at the observed *r*. These differ from the exact confidence interval, mainly for small samples. For `r = 0.42`, `N = 80`, version 1.0 gave [0.2232, 0.5875]. For large N, version 1.0 could also give strongly incorrect limits because of its numerical integration. This started at N = 371 for r = 0.98, and at higher N for weaker correlations.

## Notes
- The counter at the bottom of the page shows total page views (hits.sh, free).  
- No cookies, no server. Runs entirely client-side.

## How to cite this tool
de Winter, J. C. F. (2026). Pearson r — confidence intervals (Version 2.0) [Web application]. https://joostdewinter.github.io/pearson-r-ci/

## Contact
Joost de Winter, j.c.f.dewinter@tudelft.nl

## References
Fisher, R. A. (1921). On the “probable error” of a coefficient of correlation deduced from a small sample. _Metron, 1_, 3–32. http://hdl.handle.net/2440/15169

Fisher, R. A. (1925). _Statistical methods for research workers_. Oliver and Boyd.

Hotelling, H. (1953). New light on the correlation coefficient and its transforms. _Journal of the Royal Statistical Society. Series B (Methodological), 15_, 193–232. https://doi.org/10.1111/j.2517-6161.1953.tb00135.x
