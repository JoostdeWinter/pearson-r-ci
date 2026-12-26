# Pearson r — Confidence Intervals

[**Live tool**](https://joostdewinter.github.io/pearson-r-ci/)  

Interactive tool to compute the exact confidence interval of a Pearson correlation coefficient *r*, and to test whether two correlation coefficients differ significantly.

## One correlation
- **Exact interval:** inverts the exact sampling distribution of *r* for bivariate normal data (**Hotelling, 1953**). The lower limit is the population correlation ρ for which a sample correlation of *r* or higher has probability α/2. The upper limit is the ρ for which a sample correlation of *r* or lower has probability α/2.
- **Fisher z approximation:** shown for comparison.

Example: `r = 0.42`, `N = 80`, `95%` → CI = **[0.2192, 0.5832]**.

## Two correlations
For two independent samples, the tool gives an exact two-sided p-value for the null hypothesis ρ1 = ρ2.

- **Difference:** d = artanh r1 − artanh r2.
- **Exact p-value:** for a given common ρ, the probability p(ρ) of a difference at least as large as the observed one is calculated from Hotelling's exact sampling distribution of both correlations. The common ρ is unknown. The exact p-value is the largest p(ρ) over all values of ρ (Berger & Boos, 1994). The largest value always occurs at ρ = 0. The proof is on the page, under Method. A true null hypothesis is therefore rejected in at most 5% of cases at α = 0.05.
- **Fisher z test (approximation):** shown in small gray type for comparison.

Example: `r1 = 0.42`, `N1 = 80`, `r2 = 0.20`, `N2 = 100` → exact p = **0.1084**, Fisher z test p = 0.1085.

## Accuracy
- **Exact interval:** the tail probabilities at the two limits were compared with a 25-digit evaluation of Hotelling's equation for N = 3 to 1,000,000 and *r* = −0.95 to 0.9999. The largest relative error was 1.1 × 10⁻¹². In simulations with 1,000,000 samples per condition (N = 5, 10, 20, 80 and ρ = 0, 0.5, 0.9), the 95% interval contained ρ in 94.99% to 95.03% of samples.
- **Exact p-value:** compared with separate code based on the t distribution for about 300 combinations of r1, N1, r2, and N2, with sample sizes from 3 to 10,000. The largest absolute difference was 3.8 × 10⁻¹². Simulations with 20,000,000 pairs of samples gave the same probabilities for ρ from 0 to 1.00.

## Version history
- **2.0 (2026):** exact confidence interval, sample sizes up to 1,000,000,000, and an exact p-value for the difference between two correlations.
- **1.0 (2025):** reported quantiles of the sampling distribution with ρ fixed at the observed *r*. These differ from the exact confidence interval, mainly for small samples. For `r = 0.42`, `N = 80`, version 1.0 gave [0.2232, 0.5875]. For large N, version 1.0 could also give strongly incorrect limits because of its numerical integration. This started at N = 371 for r = 0.98, and at higher N for weaker correlations.

## Notes
- The counter at the bottom of the page shows total page views (hits.sh, free).  
- No cookies, no server. Runs entirely client-side.

## How to cite this tool
de Winter, J. C. F. (2026). Pearson r — confidence intervals (Version 2.0) [Web application]. https://joostdewinter.github.io/pearson-r-ci/

## Contact
Joost de Winter, j.c.f.dewinter@tudelft.nl

## References
Berger, R. L., & Boos, D. D. (1994). P values maximized over a confidence set for the nuisance parameter. _Journal of the American Statistical Association, 89_, 1012–1016. https://doi.org/10.1080/01621459.1994.10476836

de Winter, J. C. F., Gosling, S. D., & Potter, J. (2016). Comparing the Pearson and Spearman correlation coefficients across distributions and sample sizes: A tutorial using simulations and empirical data. _Psychological Methods, 21_, 273–290. https://doi.org/10.1037/met0000079

Fisher, R. A. (1921). On the “probable error” of a coefficient of correlation deduced from a small sample. _Metron, 1_, 3–32. http://hdl.handle.net/2440/15169

Fisher, R. A. (1925). _Statistical methods for research workers_. Oliver and Boyd.

Hotelling, H. (1953). New light on the correlation coefficient and its transforms. _Journal of the Royal Statistical Society. Series B (Methodological), 15_, 193–232. https://doi.org/10.1111/j.2517-6161.1953.tb00135.x
