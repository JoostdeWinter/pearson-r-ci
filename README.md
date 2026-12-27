# Pearson r and t test — Confidence Intervals

[**Live tool**](https://joostdewinter.github.io/pearson-r-ci/)  

Interactive tool for exact confidence intervals, p-values, and required sample sizes. It covers two topics:

- **Pearson correlation:** one correlation, or the difference between two correlations.
- ***t* test:** the difference between two means, for a between-subjects or a within-subjects design.

Each topic has a separate analysis for the observed values (confidence interval and p-value) and for assumed population values (power analysis). For two means, a third analysis gives the p-value if the two confidence intervals touch, and a fourth compares the power of a between-subjects and a within-subjects design.

## Pearson correlation: one correlation
- **Exact interval:** inverts the exact sampling distribution of *r* for bivariate normal data (**Hotelling, 1953**). The lower limit is the population correlation for which a sample correlation of *r* or higher has probability α/2. The upper limit is the population correlation for which a sample correlation of *r* or lower has probability α/2.
- **Exact p-value:** compares *r* with a reference correlation, which is 0 or any other value. It is twice the smaller of the two tail probabilities of *r* if the population correlation equals the reference. It is below α if the reference lies outside the confidence interval.
- **Fisher z approximations:** shown in small gray type for comparison.

Example: `r = 0.42`, `N = 80`, `95%` → CI = **[0.219150, 0.583157]**. Compared with 0: p = **1.051266 × 10⁻⁴**. Compared with 0.30: p = **0.230952**.

## Pearson correlation: two correlations
For two independent samples, the tool gives an exact two-sided p-value for the difference between the two correlations.

- **Size of the difference:** D = (r1 − r2) / (1 − r1 r2), which equals tanh(artanh r1 − artanh r2). The figures show the exact distributions of r1, r2, and D. D is shown for population correlations of 0, which give the largest p-value. The shaded area is this p-value.
- **Exact p-value:** for a given common population correlation, the probability of a difference at least as large as the observed one is calculated from Hotelling's exact sampling distribution of both correlations. The common population correlation is unknown. The exact p-value is the largest probability over all its values. The largest value always occurs at a population correlation of 0. The proof is on the page, under Method. If the population correlations are equal, at most 5% of the differences are therefore significant at α = 0.05.
- **Fisher z test (approximation):** shown in small gray type for comparison.

Example: `r1 = 0.42`, `N1 = 80`, `r2 = 0.20`, `N2 = 100` → exact p = **0.108430**, Fisher z test p = 0.108513.

## Pearson correlation: sample size for a given power
The power analysis gives the smallest sample size for 80%, 90%, 95%, or 99% power. Power is the probability of a significant result. The power analysis has its own input: the assumed population correlations, the significance level α of the two-sided test, and the power. A graph shows the exact power for sample sizes from 3 to 10,000.

- **One correlation:** the required N for detecting a correlation significantly different from 0. Example: population correlation 0.30, α = 0.05, 80% power → N = **84**.
- **Two correlations:** the required N2 for a fixed N1, the required N1 for a fixed N2, and the required N for equal sample sizes. Example: population correlations 0.50 and 0.30, α = 0.05, 80% power → N2 = **437** for N1 = 200, N1 = **254** for N2 = 300, and N1 = N2 = **276**.

## t test: confidence intervals and p-value
The input is either Cohen's *d* with the numbers of participants, or the means, the SDs, and the numbers of participants.

**Cohen's d**
- **Exact confidence interval of the population value:** from the noncentral *t* distribution (**Johnson & Welch, 1940**). The lower limit is the population *d* for which an observed *d* of this size or higher has probability α/2. The upper limit is the population *d* for which an observed *d* of this size or lower has probability α/2.
- **Exact p-value:** two-sided, compared with a reference *d*, which is 0 or any other value. For 0, it is the p-value of the *t* test.
- **Between-subjects:** *d* is the difference between the means divided by the pooled SD.
- **Within-subjects:** *d*z is the mean of the differences divided by the SD of the differences.

Example (between-subjects): *d* = 0.70, 20 and 25 participants → 95% CI = **[0.089964, 1.302383]**, p = **0.024376**.

Example (within-subjects): *d*z = 0.70, 20 participants → 95% CI = **[0.201823, 1.183520]**, p = **0.005507**.

**Means and SDs**
- **Confidence intervals:** for each population mean and for the difference between the population means, from Student's *t* distribution, and for the population Cohen's *d*. A within-subjects design also needs the observed correlation between the two conditions.
- **p-value:** two-sided, for the observed difference compared with a reference difference, which is 0 or any other value.
- **Between-subjects:** *t* test with the pooled SD and n1 + n2 − 2 degrees of freedom. It assumes equal population SDs.
- **Within-subjects:** paired *t* test with n − 1 degrees of freedom.

Example (between-subjects): means of 60 and 50, SDs of 16 and 14, 20 and 25 participants → difference 10, 95% CI = **[0.975207, 19.024793]**, p = **0.030692**.

Example (within-subjects): the same means and SDs, 20 participants, correlation 0.50 → 95% CI = **[2.933137, 17.066863]**, p = **0.008012**.

## t test: touching confidence intervals
If the confidence intervals of two means touch, the p-value of the difference still depends on the two sample SDs and, for a within-subjects design, on the sample correlation. The tool gives the exact distribution of the p-value among experiments in which the intervals touch, with its median and its 2.5th and 97.5th percentiles. It assumes normal distributions with equal population means and SDs. Touching means that the gap or overlap, in the units of the scores, approaches zero.

| 95% intervals | Median p | 2.5th to 97.5th percentile |
|---|---|---|
| Between-subjects, 10 and 10 | 0.005258 | 0.004972 to 0.008467 |
| Between-subjects, 20 and 25 | 0.005468 | 0.004690 to 0.009028 |
| Between-subjects, 5 and 50 | 0.052782 | 0.002271 to 0.268919 |
| Within-subjects, 20, population correlation 0.50 | 0.001502 | 3.994867 × 10⁻⁵ to 0.010645 |

For equal group sizes, the median p-value is about 0.005. For unequal group sizes, it can be above 0.05.

## t test: number of participants for a given power
The power follows from the noncentral *t* distribution (**Johnson & Welch, 1940**). The input is the assumed population Cohen's *d*, the significance level α, and the power. A within-subjects design also needs the assumed population correlation.

Example: *d* = 0.50, α = 0.05, 80% power → n = **64** per group for a between-subjects design, and n = **34** for a within-subjects design with a population correlation of 0.50.

## t test: between versus within
The tool gives the exact power of a between-subjects and a within-subjects design with the same number of participants per condition *n*. The between-subjects design then has 2*n* participants, and the within-subjects design *n*. The graphs show the power as a function of *n*, the power as a function of the population correlation between the conditions, and the difference in power for both together. The tool also gives the correlation at which both designs have equal power. The comparison assumes normal distributions, equal population SDs, and no carry-over between the conditions.

Example: *d* = 0.50, n = 20 per condition, population correlation 0.50, α = 0.05 → power **33.7939%** (between-subjects, 40 participants) and **56.4504%** (within-subjects, 20 participants). Both designs have equal power at a population correlation of **0.050915**.

## Accuracy
- **Exact interval:** the tail probabilities at the two limits were compared with a 25-digit evaluation of Hotelling's equation for N = 3 to 1,000,000 and *r* = −0.95 to 0.9999. The largest relative error was 1.1 × 10⁻¹². In simulations with 1,000,000 samples per condition (N = 5, 10, 20, 80 and population correlations of 0, 0.5, 0.9), the 95% interval contained the population correlation in 94.99% to 95.03% of samples.
- **Exact p-value of one correlation:** compared with separate code for 252 combinations of *r*, N, and the reference correlation. The largest difference was 1.7 × 10⁻¹³.
- **Exact p-value of the difference:** compared with separate code based on the t distribution for about 300 combinations of r1, N1, r2, and N2, with sample sizes from 3 to 10,000. The largest absolute difference was 3.8 × 10⁻¹². Simulations with 20,000,000 pairs of samples gave the same probabilities for population correlations from 0 to 1.00.
- **Statistical power:** compared with separate code for 280 combinations of correlations, sample sizes, α, and power. The largest difference was 1.2 × 10⁻¹¹.

- **t test:** p-values compared with a 40-digit calculation for 312 combinations of *t* and the degrees of freedom. The largest relative difference was 1.6 × 10⁻¹³. The confidence limits, *t*, and *d* were the same as those of separate code for 240 random data sets.
- **Cohen's d:** the limits, *t*, and the p-values were the same as those of separate code for 300 combinations of settings. In 5,000,000 simulated experiments with raw data, the 95% interval contained the population value in 94.98% to 95.04% of the experiments.
- **Power of the t test:** the required number of participants was the same as that of separate code in 450 cases. The largest difference in power was 2.2 × 10⁻¹¹.
- **Between versus within:** both powers and their difference compared with separate code for 300 combinations of *d*, *n*, the population correlation, and α. All shown values were the same. The correlation with equal power was compared with a 120-digit calculation for 30 combinations. The largest difference was 6.6 × 10⁻¹¹.
- **Touching confidence intervals:** compared with separate code for 440 designs. The largest difference in probability was 9.5 × 10⁻¹⁰. Simulations with 320,000,000 experiments with raw data agreed within sampling error for seven designs.

## Version history
- **3.4 (2026):** Cohen's *d* as input of the *t* test, with its exact confidence interval and p-value.
- **3.3 (2026):** faster calculations and drawing. All shown numbers are the same as in version 3.2.
- **3.2 (2026):** the p-values for touching confidence intervals now apply to experiments in which the intervals touch. In versions 3.0 and 3.1, all combinations of sample SDs had the same frequency as among all experiments, and the means were placed such that the intervals touch. The difference is small for equal group sizes and large for unequal group sizes. Also in this version: observed correlations of −1 and 1 for the within-subjects *t* test, and a faster power analysis for two correlations.
- **3.1 (2026):** comparison of the power of between-subjects and within-subjects designs.
- **3.0 (2026):** *t* test for two means (between-subjects and within-subjects), with confidence intervals, p-value, power analysis, and the p-value if two confidence intervals touch.
- **2.0 (2026):** exact confidence interval, sample sizes up to 1,000,000,000, exact p-values for one correlation and for the difference between two correlations, and the sample size for a given power.
- **1.0 (2025):** reported quantiles of the sampling distribution with the population correlation fixed at the observed *r*. These differ from the exact confidence interval, mainly for small samples. For `r = 0.42`, `N = 80`, version 1.0 gave [0.2232, 0.5875]. For large N, version 1.0 could also give strongly incorrect limits because of its numerical integration. This started at N = 371 for r = 0.98, and at higher N for weaker correlations.

## Notes
- The counter at the bottom of the page shows total page views (hits.sh, free).  
- No cookies, no server. Runs entirely client-side.

## How to cite this tool
de Winter, J. C. F. (2026). Pearson r and t test — confidence intervals (Version 3.4) [Web application]. https://joostdewinter.github.io/pearson-r-ci/

## Contact
Joost de Winter, j.c.f.dewinter@tudelft.nl

## References
Fisher, R. A. (1921). On the “probable error” of a coefficient of correlation deduced from a small sample. _Metron, 1_, 3–32. http://hdl.handle.net/2440/15169

Fisher, R. A. (1925). _Statistical methods for research workers_. Oliver and Boyd.

Hotelling, H. (1953). New light on the correlation coefficient and its transforms. _Journal of the Royal Statistical Society. Series B (Methodological), 15_, 193–232. https://doi.org/10.1111/j.2517-6161.1953.tb00135.x

Johnson, N. L., & Welch, B. L. (1940). Applications of the non-central t-distribution. _Biometrika, 31_, 362–389. https://doi.org/10.1093/biomet/31.3-4.362

Student. (1908). The probable error of a mean. _Biometrika, 6_, 1–25. https://doi.org/10.1093/biomet/6.1.1
