# Exact statistics: correlation, t test, ANOVA, regression and reliability

[**Live tool**](https://joostdewinter.github.io/pearson-r-ci/)  

Interactive tool for exact confidence intervals, p-values, and required sample sizes. It covers these topics:

- **Pearson correlation:** one correlation, or the difference between two correlations.
- ***t* test:** the difference between two means, for a between-subjects or a within-subjects design.
- **ANOVA:** one or two factors, with between-subjects, repeated measures, and mixed designs, including interactions.
- **Multiple regression:** two correlated predictors (multicollinearity), with a 3D graph of the fitted regression plane.
- **Reliability:** Cronbach's alpha and the intraclass correlation, the number of items or trials, and the effect of measurement error on a correlation.
- **Weights:** how many people have to rank ten weights for a given correlation with the order by weight (Spearman–Brown).
- **True and false positives:** the share of significant findings that are true.

The first four topics have a separate analysis for the observed values (confidence interval and p-value) and for assumed population values (power analysis). Each page shows the question with its input on the left and the answer on the right. For the *t* test, a third analysis gives the p-value if the two confidence intervals touch, a fourth compares the power of a between-subjects and a within-subjects design, and a fifth compares the number of participants with the number of trials per participant. The power pages give the required sample size, the power for a chosen sample size, and the smallest effect that reaches the chosen power. The analyses of correlations, means and regression show example data with exactly the entered statistics, which can be saved as a CSV file. Worked examples are available under “Tutorial”. Most power pages list typical effect sizes from published overviews.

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
- **Two correlations:** the power for the chosen N1 and N2, and the required N for equal sample sizes. If the box N1 = N2 is not ticked, also the required N2 for the chosen N1, and the required N1 for the chosen N2. Example: population correlations 0.50 and 0.30, α = 0.05, 80% power → N1 = N2 = **276**, N2 = **437** for N1 = 200, and N1 = **254** for N2 = 300.

## t test: confidence intervals and p-value
The input is Cohen's *d* or the observed *t* with the numbers of participants, or the means, the SDs, and the numbers of participants.

**Cohen's d**
- **Exact confidence interval of the population value:** from the noncentral *t* distribution (**Johnson & Welch, 1940**). The lower limit is the population *d* for which an observed *d* of this size or higher has probability α/2. The upper limit is the population *d* for which an observed *d* of this size or lower has probability α/2.
- **Exact p-value:** two-sided, compared with a reference *d*, which is 0 or any other value. For 0, it is the p-value of the *t* test.
- **Between-subjects:** *d* is the difference between the means divided by the pooled SD.
- **Within-subjects:** *d*z is the mean of the differences divided by the SD of the differences.

Example (between-subjects): *d* = 0.70, 20 and 25 participants → 95% CI = **[0.089964, 1.302383]**, p = **0.024376**.

Example (within-subjects): *d*z = 0.70, 20 participants → 95% CI = **[0.201823, 1.183520]**, p = **0.005507**.

**Means and SDs**
- **Confidence intervals:** for each population mean and for the difference between the population means, from Student's *t* distribution, and for the population Cohen's *d*. A within-subjects design also needs the observed correlation between the two conditions.
- **Hedges' *g*:** Cohen's *d* corrected for its bias in small samples, with the exact correction factor (**Hedges, 1981**).
- **Probability that a person in group 1 scores higher than a person in group 2:** Φ(*d* / √2), with its exact confidence interval. For a within-subjects design, it is the probability that a person scores higher in condition 1 than in condition 2, Φ(*d*z) (**McGraw & Wong, 1992**).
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
The power follows from the noncentral *t* distribution (**Johnson & Welch, 1940**). The input is the assumed population Cohen's *d*, the significance level α, and the power. A within-subjects design also needs the assumed population correlation. For a between-subjects design, the tool also gives the power for the chosen n1 and n2.

Example: *d* = 0.50, α = 0.05, 80% power → n = **64** per group for a between-subjects design, and n = **34** for a within-subjects design with a population correlation of 0.50.

## t test: between versus within
The tool gives the exact power of a between-subjects and a within-subjects design with the same number of participants per condition *n*. The between-subjects design then has 2*n* participants, and the within-subjects design *n*. The graphs show the power as a function of *n*, the power as a function of the population correlation between the conditions, and the difference in power for both together. The tool also gives the correlation at which both designs have equal power. The comparison assumes normal distributions, equal population SDs, and no carry-over between the conditions.

Example: *d* = 0.50, n = 20 per condition, population correlation 0.50, α = 0.05 → power **33.793903%** (between-subjects, 40 participants) and **56.450442%** (within-subjects, 20 participants). Both designs have equal power at a population correlation of **0.050915**.

## t test: participants versus trials
The power of an experiment depends on the number of participants *n* and on the number of trials *m*. For a within-subjects design with *m* trials per condition, the observed effect of a participant has the variance τ² + 2σ² / *m*. The effect of a participant is the mean score in condition 2 minus the mean score in condition 1, over an unlimited number of trials. The effect has mean Δ and SD τ in the population. σ is the SD of the scores of one participant across trials. For a between-subjects design, the observed mean score of a participant has the variance τ² + σ² / *m*, where τ is the population SD of the participants' mean scores over an unlimited number of trials. The exact power then follows from the noncentral *t* distribution (**Johnson & Welch, 1940**).

The tool gives the required number of participants for each number of trials, and the combination with the least total time. The total time follows from the time per participant for consent, instructions, etc., and the time per trial. For a given total time, the variance of the observed difference between the means is lowest at *m* = (σ / τ) √(time per participant for consent, instructions, etc. / time per trial).

Example (within-subjects): Δ = 20, τ = 40, σ = 200, 5 minutes per participant for consent, instructions, etc., 3 seconds per trial, α = 0.05, 80% power → least total time with *m* = **53** trials per condition and *n* = **63** participants. With 10 trials per condition, *n* = **191**. With an unlimited number of trials, *n* = **34**.

## ANOVA: confidence interval and p-value
The input is the observed *F*, the number of levels of factor A and factor B, and the number of participants. With two factors, the tested effect is main effect A, main effect B, or the interaction A × B.

- **Exact p-value:** from the *F* distribution (**Fisher, 1925**).
- **Exact confidence interval of the population partial η²:** from the noncentral *F* distribution (**Patnaik, 1949; Venables, 1975**). Partial η² is the sum of squares of the effect divided by the sum of squares of the effect plus that of the error. The population value is this ratio for an unlimited number of participants.
- **Repeated measures:** *F* has exactly this distribution with sphericity, which means that all differences between the conditions have the same population SD (**Huynh & Feldt, 1970**).

Example (between-subjects): *F* = 5.00, one factor with 3 levels, 20 participants per condition → degrees of freedom 2, 57, p = **0.009984**, partial η² = 0.149254, 95% CI = **[0.009900, 0.299978]**.

Example (repeated measures): *F* = 5.00, one factor with 3 levels, 20 participants → degrees of freedom 2, 38, p = **0.011811**, partial η² = 0.208333, 95% CI = **[0.012293, 0.394686]**.

## ANOVA: number of participants for a given power
The input is the assumed population Cohen's *f*, the number of levels, the significance level α, and the power. A repeated measures or mixed design also needs the assumed population correlation between the conditions. The power follows from the noncentral *F* distribution.

Example: *f* = 0.25, one factor with 3 levels, α = 0.05, 80% power → n = **53** per condition for a between-subjects design, and n = **28** for repeated measures with a population correlation of 0.50.

## ANOVA: 2 × 2 interaction
The input is the assumed population mean of the four conditions, the population SD, and the number of participants. The tool gives the exact power and the required number of participants for both main effects and the interaction. The interaction is the difference between B2 and B1 in A2, minus the difference between B2 and B1 in A1. With two levels per factor, each *F* test equals a two-sided *t* test, and sphericity is always met.

Example (between-subjects): means of 50 (A1 with B1), 55 (A1 with B2), 60 (A2 with B1), and 75 (A2 with B2), SD 20, 20 participants per condition, α = 0.05 → power **91.172609%** (main effect A, difference 15), **59.786551%** (main effect B, difference 10), and **19.708473%** (interaction, difference 10). For 80% power, **15**, **32**, and **127** participants per condition are required.

## Multiple regression: confidence interval and p-value
The input is the observed correlation of each of two predictors with the outcome (r1 and r2), the observed correlation between the two predictors (r12), the number of participants *n*, and the confidence level. The predictors and the outcome are standardized and follow a multivariate normal distribution.

- **Observed regression coefficients:** b1 = (r1 − r12 r2) / (1 − r12²) and b2 = (r2 − r12 r1) / (1 − r12²). Their difference is b1 − b2 = (r1 − r2) / (1 − r12). With a strong correlation between the two predictors (multicollinearity), a small difference between r1 and r2 therefore gives a large difference between b1 and b2, and the two coefficients can have opposite signs.
- **3D graph:** the fitted regression plane, with an example of at most 200 participants whose scores have exactly the observed correlations. A drag turns the graph.
- **Exact p-value:** the two-sided *t* test of each observed regression coefficient against 0, with *n* − 3 degrees of freedom. It is the same test as that of the partial correlation between this predictor and the outcome, with the other predictor held constant.
- **Exact interval:** the observed partial correlation has the exact distribution of a correlation *r* in a sample of *n* − 1 participants (**Fisher, 1924**). The interval for the population partial correlation is therefore the exact interval for a correlation (**Hotelling, 1953**).

Example: `r1 = 0.50`, `r2 = 0.30`, `r12 = 0.80`, `n = 100`, `95%` → b1 = **0.722222** (p = **2.326239 × 10⁻⁶**) and b2 = **−0.277778** (p = **0.056338**). The partial correlations are 0.454257 and −0.192450, with CI = **[0.280717, 0.596022]** and **[−0.373988, 0.005271]**.

## Multiple regression: number of participants for a given power
The input is the assumed population correlation of each predictor with the outcome, the assumed population correlation between the two predictors, the significance level α, and the power. The tool gives the population regression coefficients, the population partial correlations, and for each predictor the smallest *n* with at least the chosen power for the *t* test of its regression coefficient. The power follows from the exact distribution of the observed partial correlation (**Fisher, 1924; Hotelling, 1953**).

Example: population correlations of 0.50 and 0.30 with the outcome and 0.80 between the two predictors, α = 0.05, 80% power → required *n* = **36** for predictor 1 and **210** for predictor 2. If both predictors correlate 0.30 with the outcome, the required *n* is **78** for a correlation of 0.00 between the two predictors and **712** for a correlation of 0.80.

## Reliability: confidence interval and p-value
The input is the observed Cronbach's alpha or intraclass correlation, the number of items or raters *k*, and the number of participants *n*. *F* is the mean square between participants divided by the mean square of the error. The ratio of *F* to its population value has exactly an *F* distribution (**Kristof, 1963; Shrout & Fleiss, 1979**), which gives the exact confidence interval and the exact p-value compared with a reference value. For alpha and ICC(3,1), it assumes a multivariate normal distribution with equal population SDs and equal population correlations between the items or raters. For ICC(1,1), it assumes normally distributed mean scores of the participants and independent, normally distributed errors.

- **Cronbach's alpha (Cronbach, 1951):** degrees of freedom *n* − 1 and (*n* − 1)(*k* − 1).
- **ICC(3,1), the same raters for all participants:** the same degrees of freedom. Also the interval for the mean of *k* raters, ICC(3,*k*).
- **ICC(1,1), different raters for each participant:** degrees of freedom *n* − 1 and *n*(*k* − 1). Also the interval for the mean of *k* raters, ICC(1,*k*).

Example (alpha): alpha = 0.80, 5 items, 50 participants → 95% CI = **[0.696633, 0.875868]**. Compared with 0.70: p = **0.056549**.

Example (ICC(3,1)): ICC = 0.85, 2 raters, 30 participants → 95% CI = **[0.708889, 0.925684]**, and for the mean of both raters **[0.829649, 0.961408]**.

## Reliability: number of items or trials
The reliability of the mean score on *k* items is *k r* / (1 + (*k* − 1) *r*), where *r* is the population correlation between two items (**Brown, 1910; Spearman, 1910**). The tool gives the reliability for each number of items or trials, and the number that is required for a target reliability.

Example: correlation 0.30 between two items → reliability **0.681818** with 5 items, and **10** items for a reliability of 0.80. For the Stroop effect, with a correlation of 0.0162602 for one trial per condition, **242** trials per condition are required.

## Reliability: effect on correlations
Measurement error multiplies the population correlation between two measures by √(*R*1 *R*2), where *R*1 and *R*2 are their reliabilities (**Spearman, 1904**). This brings the correlation closer to 0. The power and the required sample size then follow from the exact distribution of *r* (**Hotelling, 1953**).

Example: correlation 0.40 without measurement error, reliabilities 0.80 and 0.50 → population correlation **0.252982**. For 80% power at α = 0.05, N = **120** is required, and N = **46** without measurement error.

## Weights: Spearman–Brown for a group of judges
Each person ranks ten weights. If the ranks of one person correlate *c* with the rank by weight, the correlation between two independent people is *c*². The reliability of the mean rank of *k* people is R = k c² / (1 + (k − 1) c²), and the correlation of the mean rank with the rank by weight is √R (**Brown, 1910; Spearman, 1910**).

Example: `c = 0.41`, `k = 5` → correlation with the rank by weight = **0.708923**. A correlation of 0.90 requires **22** people. A correlation of 0.90 between two groups requires **45** people per group.

## True and false positives
The tool shows the expected outcomes of 1,000 tested hypotheses, and the share of significant findings that are true (**Ioannidis, 2005**). The input is the pre-study probability π that the effect exists, the statistical power, the significance level α, and the bias *u*, which is the share of the non-significant analyses that are reported as significant. The share is π*A* / (π*A* + (1 − π)*B*), with *A* = power + *u*(1 − power) and *B* = α + *u*(1 − α).

Example: π = 0.02, power 0.80, α = 0.05, no bias → 16 true positives and 49 false positives, so that a share of **0.246154** of the significant findings is true.

## Version history
- **5.1 (2026):** each page has a question (input) and an answer (results). For the *t* tests: input of *t* and *n*, Hedges’ *g*, and the probability that a person in one group scores higher than a person in the other group, with its exact confidence interval. Each result can be shown as a sentence for a report.
- **5.0 (2026):** power for a chosen sample size and smallest detectable effect, example data with CSV export, worked examples, and a new part: Weights (Spearman–Brown for a group of judges). Percentages have six decimals. Typical values without a published source were removed.
- **4.6 (2026):** multiple regression rebuilt in two analyses, as for the other topics: confidence interval and p-value for observed correlations, with a 3D graph of the fitted regression plane, and a power analysis for assumed population correlations. The *F* test of the model, the distribution of the estimated coefficients, and measurement error in a predictor were removed. Correct confidence interval of a mean if the mean is entered with a thousands separator and decimals, such as 1,200.5.
- **4.5 (2026):** a sample size with a comma or a space, such as 5,000 or 5 000, is read as 5000. Earlier versions read 5,000 as 5. A number that can be read in two ways gives a message. The page with true and false positives has its own significance level, so that its examples no longer change the level of the other pages. The text on Cronbach's alpha states that the input is raw alpha, which is negative if the average covariance between two items is negative. Power analyses with two groups and the 2 × 2 interaction give the total number of participants, and the typical values for reaction time give the required number of trials per condition and per participant. On a phone, the input comes directly after the first graph. Tables that were cut off on small screens now fit. A power above 99.99995% is shown as > 99.9999%.
- **4.4 (2026):** the probability of a significant *F* test of the model without a significant *t* test of a predictor is calculated faster. For an even *n* up to 64, the integral over one of its four variables now has a closed form. The calculation runs in steps, so that the page keeps responding. The graph of the estimated coefficients now shows the whole ellipse for every input. The slider for the correlation between two items or trials has steps of 0.001 up to 0.03, and the arrow keys of every slider start from the value that is shown. A correlation close to 1 or −1 is shown with more than six decimals where six decimals would give 1.000000. Also in this version: more precise texts on Cronbach's alpha, on measurement error, and on the estimated coefficients for *n* = 4.
- **4.3 (2026):** corrected probability of a significant *F* test of the model without a significant *t* test of a predictor. In version 4.2, this probability was incorrect for very strong effects with nearly perfectly correlated predictors and for *n* = 4, and its last decimals could be incorrect in other cases. Version 4.2 also gave incorrect values for the significant estimates (wrong sign and mean size) with large samples. These values are no longer included. New is a graph of both estimated coefficients together.
- **4.2 (2026):** multiple regression with two predictors: the effect of the correlation between the predictors on the power, on the required number of participants, and on the estimated coefficients, and the effect of measurement error in a predictor.
- **4.1 (2026):** the typical correlations between reaction-time trials now have seven decimals. With four decimals, the required number of trials differed by up to 1%, for example 830 in place of 822 trials for the flanker effect and a reliability of 0.80. Also in this version: Cronbach's alpha below −1, multivariate normality listed as an assumption for reliability, and correct results for extreme input on the page with participants and trials, which could stop responding in version 4.0.
- **4.0 (2026):** reliability (confidence intervals of Cronbach's alpha and of intraclass correlations, the number of items or trials, and the effect of measurement error on correlations), and the share of significant findings that are true.
- **3.9 (2026):** corrected confidence interval of the population partial η² for repeated measures and for mixed designs. In version 3.8, both limits were too low for these designs, because the noncentrality was divided by the total number of scores. Between-subjects intervals, p-values, and power are the same as in version 3.8. Also in this version: exact values at every point of the power graph for two correlations, and correct results for extreme input.
- **3.8 (2026):** ANOVA with one or two factors: between-subjects, repeated measures, and mixed designs, and the power for a 2 × 2 interaction.
- **3.7 (2026):** participants versus trials, typical effect sizes, the power for the chosen sample sizes, and a tick box that keeps two sample sizes equal.
- **3.6 (2026):** lighter sliders and figures, so that they move more smoothly. All shown numbers are the same as in version 3.5.
- **3.5 (2026):** a switch that keeps two sample sizes equal, a button that sets the reference to 0, and faster drawing.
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
de Winter, J. C. F. (2026). Exact statistics: correlation, t test, ANOVA, regression and reliability (Version 5.1) [Web application]. https://joostdewinter.github.io/pearson-r-ci/

## Author
Joost de Winter. Coding agents: Claude (Anthropic) and GPT (OpenAI).

## Contact
Joost de Winter, j.c.f.dewinter@tudelft.nl

## References
Brown, W. (1910). Some experimental results in the correlation of mental abilities. _British Journal of Psychology, 3_, 296–322. https://doi.org/10.1111/j.2044-8295.1910.tb00207.x

Brydges, C. R. (2019). Effect size guidelines, sample size calculations, and statistical power in gerontology. _Innovation in Aging, 3_, igz036. https://doi.org/10.1093/geroni/igz036

Clark, L. A., & Watson, D. (1995). Constructing validity: Basic issues in objective scale development. _Psychological Assessment, 7_, 309–319. https://doi.org/10.1037/1040-3590.7.3.309

Cohen, J. (1988). _Statistical power analysis for the behavioral sciences_ (2nd ed.). Lawrence Erlbaum Associates.

Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests. _Psychometrika, 16_, 297–334. https://doi.org/10.1007/BF02310555

Dang, J., King, K. M., & Inzlicht, M. (2020). Why are self-report and behavioral measures weakly correlated? _Trends in Cognitive Sciences, 24_, 267–269. https://doi.org/10.1016/j.tics.2020.01.007

Fisher, R. A. (1921). On the “probable error” of a coefficient of correlation deduced from a small sample. _Metron, 1_, 3–32. http://hdl.handle.net/2440/15169

Fisher, R. A. (1924). The distribution of the partial correlation coefficient. _Metron, 3_, 329–332. http://hdl.handle.net/2440/15182

Fisher, R. A. (1925). _Statistical methods for research workers_. Oliver and Boyd.

Gignac, G. E., & Szodorai, E. T. (2016). Effect size guidelines for individual differences researchers. _Personality and Individual Differences, 102_, 74–78. https://doi.org/10.1016/j.paid.2016.06.069

Hedge, C., Powell, G., & Sumner, P. (2018). The reliability paradox: Why robust cognitive tasks do not produce reliable individual differences. _Behavior Research Methods, 50_, 1166–1186. https://doi.org/10.3758/s13428-017-0935-1

Henry, S., Thielmann, I., Booth, T., & Mõttus, R. (2022). Test-retest reliability of the HEXACO-100—And the value of multiple measurements for assessing reliability. _PLoS ONE, 17_, e0262465. https://doi.org/10.1371/journal.pone.0262465

Hedges, L. V. (1981). Distribution theory for Glass’s estimator of effect size and related estimators. _Journal of Educational Statistics, 6_, 107–128. https://doi.org/10.3102/10769986006002107

Hotelling, H. (1953). New light on the correlation coefficient and its transforms. _Journal of the Royal Statistical Society. Series B (Methodological), 15_, 193–232. https://doi.org/10.1111/j.2517-6161.1953.tb00135.x

Huynh, H., & Feldt, L. S. (1970). Conditions under which mean square ratios in repeated measurements designs have exact F-distributions. _Journal of the American Statistical Association, 65_, 1582–1589. https://doi.org/10.1080/01621459.1970.10481187

Ioannidis, J. P. A. (2005). Why most published research findings are false. _PLoS Medicine, 2_, e124. https://doi.org/10.1371/journal.pmed.0020124

Johnson, N. L., & Welch, B. L. (1940). Applications of the non-central t-distribution. _Biometrika, 31_, 362–389. https://doi.org/10.1093/biomet/31.3-4.362

Kristof, W. (1963). The statistical theory of stepped-up reliability coefficients when a test has been divided into several equivalent parts. _Psychometrika, 28_, 221–238. https://doi.org/10.1007/BF02289571

Lovakov, A., & Agadullina, E. R. (2021). Empirically derived guidelines for effect size interpretation in social psychology. _European Journal of Social Psychology, 51_, 485–504. https://doi.org/10.1002/ejsp.2752

McGraw, K. O., & Wong, S. P. (1992). A common language effect size statistic. _Psychological Bulletin, 111_, 361–365. https://doi.org/10.1037/0033-2909.111.2.361

Patnaik, P. B. (1949). The non-central χ²- and F-distributions and their applications. _Biometrika, 36_, 202–232. https://doi.org/10.1093/biomet/36.1-2.202

Rouder, J. N., Kumar, A., & Haaf, J. M. (2023). Why many studies of individual differences with inhibition tasks may not localize correlations. _Psychonomic Bulletin & Review, 30_, 2049–2066. https://doi.org/10.3758/s13423-023-02293-3

Schäfer, T., & Schwarz, M. A. (2019). The meaningfulness of effect sizes in psychological research: Differences between sub-disciplines and the impact of potential biases. _Frontiers in Psychology, 10_, 813. https://doi.org/10.3389/fpsyg.2019.00813

Shrout, P. E., & Fleiss, J. L. (1979). Intraclass correlations: Uses in assessing rater reliability. _Psychological Bulletin, 86_, 420–428. https://doi.org/10.1037/0033-2909.86.2.420

Spearman, C. (1904). The proof and measurement of association between two things. _American Journal of Psychology, 15_, 72–101. https://doi.org/10.2307/1412159

Spearman, C. (1910). Correlation calculated from faulty data. _British Journal of Psychology, 3_, 271–295. https://doi.org/10.1111/j.2044-8295.1910.tb00206.x

Student. (1908). The probable error of a mean. _Biometrika, 6_, 1–25. https://doi.org/10.1093/biomet/6.1.1

Venables, W. (1975). Calculation of confidence intervals for noncentrality parameters. _Journal of the Royal Statistical Society. Series B (Methodological), 37_, 406–412. https://doi.org/10.1111/j.2517-6161.1975.tb01554.x
