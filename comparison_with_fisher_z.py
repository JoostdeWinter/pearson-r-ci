"""Exact distribution of the Pearson correlation compared with Fisher z.

Calculates the numbers and draws the graphs of the comparison between the exact
method and the Fisher z approximation, for one and for two correlations. The
exact method uses the density of r for a bivariate normal distribution
(Hotelling, 1953, https://doi.org/10.1111/j.2517-6161.1953.tb00135.x).
All results come from numerical integration. No random numbers are used.

Requires numpy, scipy and matplotlib. Run: python comparison_with_fisher_z.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize, special, stats
from scipy.integrate import cumulative_simpson

NODES, WEIGHTS = np.polynomial.legendre.leggauss(200)


# Exact distribution of r

def log_cosh(x):
    return np.abs(x) + np.log1p(np.exp(-2 * np.abs(x))) - np.log(2)


def density_z(z, n, r_pop):
    """Exact density of artanh(r) for sample size n and population correlation r_pop."""
    z_pop = np.arctanh(r_pop)
    log_c = (np.log(n - 2) + special.gammaln(n - 1) - 0.5 * np.log(2 * np.pi)
             - special.gammaln(n - 0.5))
    log_f = log_c + 0.5 * (log_cosh(z) - log_cosh(z_pop)) - (n - 1.5) * log_cosh(z - z_pop)
    return np.exp(log_f) * special.hyp2f1(0.5, 0.5, n - 0.5, (1 + r_pop * np.tanh(z)) / 2)


def integrate(f, a, b, pieces=8):
    edges = np.linspace(a, b, pieces + 1)
    total = 0
    for p, q in zip(edges[:-1], edges[1:]):
        total += (q - p) / 2 * np.dot(WEIGHTS, f((p + q) / 2 + (q - p) / 2 * NODES))
    return total


def span(n):
    """Distance from artanh(r_pop) beyond which the density is negligible."""
    if n < 30:
        return 40 / (n - 2) ** 0.9 + 14 / np.sqrt(max(n - 3, 1))
    return 12 / np.sqrt(n - 3)


def prob_above(r, n, r_pop):
    """Probability of a sample correlation of r or higher."""
    z, z_pop = np.arctanh(r), np.arctanh(r_pop)
    if z >= z_pop:
        return integrate(lambda x: density_z(x, n, r_pop), z, max(z, z_pop) + span(n))
    return 1 - prob_below(r, n, r_pop)


def prob_below(r, n, r_pop):
    """Probability of a sample correlation of r or lower."""
    if r <= r_pop:
        return prob_above(-r, n, -r_pop)
    return 1 - prob_above(r, n, r_pop)


# One correlation

def exact_interval(r, n, alpha=0.05):
    z = np.arctanh(r)
    width = (8 if n > 12 else 14) / np.sqrt(max(n - 3, 1))

    def limit(p):
        return np.tanh(optimize.brentq(lambda t: prob_above(r, n, np.tanh(t)) - p,
                                       z - width, z + width, xtol=1e-13))
    return limit(alpha / 2), limit(1 - alpha / 2)


def fisher_interval(r, n, alpha=0.05):
    half = stats.norm.ppf(1 - alpha / 2) / np.sqrt(n - 3)
    return np.tanh(np.arctanh(r) - half), np.tanh(np.arctanh(r) + half)


def exact_p(r, n, r_ref=0):
    return 2 * min(prob_above(r, n, r_ref), prob_below(r, n, r_ref))


def fisher_p(r, n, r_ref=0):
    return 2 * stats.norm.sf(abs(np.arctanh(r) - np.arctanh(r_ref)) * np.sqrt(n - 3))


def fisher_misses(n, r_pop, alpha=0.05):
    """Exact probabilities that the Fisher z interval lies above and below r_pop."""
    half, z_pop = stats.norm.ppf(1 - alpha / 2) / np.sqrt(n - 3), np.arctanh(r_pop)
    return (prob_above(np.tanh(z_pop + half), n, r_pop),
            prob_below(np.tanh(z_pop - half), n, r_pop))


def fisher_false_positives(n, alpha):
    """Exact false positive rate of the Fisher z test of a population correlation of 0."""
    return 2 * prob_above(np.tanh(stats.norm.ppf(1 - alpha / 2) / np.sqrt(n - 3)), n, 0)


def critical_r(n, alpha=0.05):
    t = stats.t.ppf(1 - alpha / 2, n - 2)
    return t / np.sqrt(n - 2 + t * t)


def exact_power(r_pop, n, alpha=0.05):
    c = critical_r(n, alpha)
    return prob_above(c, n, r_pop) + prob_below(-c, n, r_pop)


def fisher_power(r_pop, n, alpha=0.05):
    c, shift = stats.norm.ppf(1 - alpha / 2), np.arctanh(r_pop) * np.sqrt(n - 3)
    return stats.norm.sf(c - shift) + stats.norm.cdf(-c - shift)


def required_n(r_pop, power_function, target=0.80):
    n = 4
    while power_function(r_pop, n) < target:
        n += 1
    return n


def expected_range(r_pop, n, alpha=0.05):
    """Middle 1 - alpha of the sample correlations for a population correlation r_pop."""
    z_pop, width = np.arctanh(r_pop), 6 / np.sqrt(n - 3)
    return tuple(np.tanh(optimize.brentq(lambda z: prob_below(np.tanh(z), n, r_pop) - p,
                                         z_pop - width, z_pop + width))
                 for p in (alpha / 2, 1 - alpha / 2))


def coverage_expected_range(r_pop, n, alpha=0.05):
    """Coverage if expected_range(r, n) is used as the confidence interval of an observed r."""
    z_pop, width = np.arctanh(r_pop), 8 / np.sqrt(n - 3)
    low, high = (np.tanh(optimize.brentq(lambda z: prob_above(r_pop, n, np.tanh(z)) - p,
                                         z_pop - width, z_pop + width))
                 for p in (alpha / 2, 1 - alpha / 2))
    return prob_above(low, n, r_pop) - prob_above(high, n, r_pop)


# Two independent correlations with the same population correlation

def prob_difference(d, n1, n2, r_pop=0):
    """Probability that |artanh(r1) - artanh(r2)| is d or larger. Largest at r_pop = 0."""
    z_pop = np.arctanh(r_pop)
    z = np.linspace(z_pop - span(n2) - d - 1, z_pop + span(n2) + d + 1, 40001)
    cumulative = cumulative_simpson(density_z(z, n2, r_pop), x=z, initial=0)
    cumulative /= cumulative[-1]
    return integrate(lambda x: density_z(x, n1, r_pop)
                     * (np.interp(x - d, z, cumulative) + 1 - np.interp(x + d, z, cumulative)),
                     z_pop - span(n1), z_pop + span(n1), 12)


def print_results():
    print("Observed r = 0.42, N = 80")
    print("  exact    %.6f to %.6f, p = %.6e" % (*exact_interval(.42, 80), exact_p(.42, 80)))
    print("  Fisher z %.6f to %.6f, p = %.6e" % (*fisher_interval(.42, 80), fisher_p(.42, 80)))

    print("\n95% confidence intervals: r, N, exact, Fisher z")
    for r in (.30, .70):
        for n in (5, 10, 20, 50, 100):
            print("  %.2f %4d   %6.3f to %.3f   %6.3f to %.3f"
                  % (r, n, *exact_interval(r, n), *fisher_interval(r, n)))

    coverage = [1 - sum(fisher_misses(n, r)) for r in np.arange(0, .91, .1)
                for n in (*range(10, 60), 100, 200, 500, 1000)]
    print("\nCoverage of the 95%% Fisher z interval, r_pop 0 to 0.90, N from 10: %.2f%% to %.2f%%"
          % (100 * min(coverage), 100 * max(coverage)))
    print("Fisher z interval above and below r_pop = 0.70 (%)")
    for n in (10, 20, 50, 100):
        print("  N = %3d: %.2f and %.2f" % (n, *(100 * m for m in fisher_misses(n, .70))))

    print("\nFalse positive rate of the Fisher z test of r_pop = 0 (%)")
    for alpha in (.05, .01, .001):
        print("  alpha = %5.3f: " % alpha + ", ".join(
            "N = %d: %.3f" % (n, 100 * fisher_false_positives(n, alpha)) for n in (10, 20, 50, 100)))

    print("\nTwo correlations, 0.42 (N = 80) and 0.20 (N = 100)")
    d = np.arctanh(.42) - np.arctanh(.20)
    print("  exact p = %.6f, Fisher z p = %.6f"
          % (prob_difference(d, 80, 100), 2 * stats.norm.sf(d / np.sqrt(1 / 77 + 1 / 97))))
    print("False positive rate with 10 participants per sample (%)")
    for alpha in (.05, .001):
        c_fisher = stats.norm.ppf(1 - alpha / 2) * np.sqrt(2 / 7)
        c_exact = optimize.brentq(lambda t: prob_difference(t, 10, 10) - alpha, .01, 6)
        for r_pop in (0, .90):
            print("  alpha = %5.3f, r_pop = %.2f: Fisher z %.3f, exact %.3f"
                  % (alpha, r_pop, 100 * prob_difference(c_fisher, 10, 10, r_pop),
                     100 * prob_difference(c_exact, 10, 10, r_pop)))

    print("\nRequired N for 80% power: r_pop, exact, Fisher z")
    for r_pop in np.arange(.1, .91, .1):
        print("  %.2f %4d %4d" % (r_pop, required_n(r_pop, exact_power), required_n(r_pop, fisher_power)))

    print("\nObserved and assumed values")
    print("  r = 0.70, N = 20: confidence interval %.3f to %.3f" % exact_interval(.70, 20))
    print("  r_pop = 0.70, N = 20: middle 95%% of samples %.3f to %.3f" % expected_range(.70, 20))
    print("  coverage if the second range is used as confidence interval: %.1f%% (N = 20), %.1f%% (N = 10)"
          % (100 * coverage_expected_range(.70, 20), 100 * coverage_expected_range(.70, 10)))
    low, high = exact_interval(.42, 80)
    print("  required N for 80%% power at r_pop = %.3f, 0.420 and %.3f: %d, %d and %d"
          % (low, high, *(required_n(r, exact_power) for r in (low, .42, high))))
    print("  power at N = 80 if r_pop equals the critical correlation %.3f: %.1f%%"
          % (critical_r(80), 100 * exact_power(critical_r(80), 80)))


BLUE, RED, GREEN, BLACK = "#0a4bff", "#d62020", "#008a3c", "#000000"
POP = r"$r_{\mathrm{pop}}$"


def draw_error_rates(filename):
    sizes = np.unique(np.round(np.geomspace(5, 1000, 60)).astype(int))
    fig, (left, right) = plt.subplots(1, 2, figsize=(13, 5.4))
    misses = 100 * np.array([fisher_misses(n, .70) for n in sizes])
    left.plot(sizes, misses[:, 0], color=RED)
    left.plot(sizes, misses[:, 1], color=BLUE)
    left.axhline(2.5, color=BLACK, lw=2.2, ls=(0, (4, 2)))
    left.text(17, 3.13, "Fisher $z$: interval lies above " + POP, color=RED)
    left.text(17, 1.72, "Fisher $z$: interval lies below " + POP, color=BLUE)
    left.text(5.3, 2.53, "Exact: 2.5% on each side", va="bottom")
    left.set_ylim(1, 3.6)
    left.set_ylabel("Samples whose 95% interval\nmisses " + POP + " (%)")
    left.set_title("a. Confidence interval, " + POP + " = 0.70", loc="left", fontsize=16, fontweight="bold")
    for alpha, color, x, y in ((.001, RED, 12, 2.02), (.01, GREEN, 5.2, 1.41), (.05, BLUE, 5.2, .86)):
        right.plot(sizes, [fisher_false_positives(n, alpha) / alpha for n in sizes], color=color)
        right.text(x, y, "α = %g" % alpha, color=color)
    right.axhline(1, color=BLACK, lw=2.2, ls=(0, (4, 2)))
    right.text(1000, .97, "Exact: ratio of 1", ha="right", va="top")
    right.set_ylim(.6, 3.3)
    right.set_ylabel("False positive rate of Fisher $z$ test\ndivided by α")
    right.set_title("b. Test of " + POP + " = 0", loc="left", fontsize=16, fontweight="bold")
    for ax in (left, right):
        ax.set_xscale("log")
        ax.set_xticks([5, 10, 20, 50, 100, 200, 500, 1000])
        ax.set_xticklabels(["5", "10", "20", "50", "100", "200", "500", "1,000"])
        ax.minorticks_off()
        ax.set_xlim(5, 1050)
        ax.set_xlabel("Sample size $N$")
    fig.tight_layout(w_pad=3)
    fig.savefig(filename, dpi=200)
    plt.close(fig)


def draw_observed_and_assumed(filename, r=.70, n=20):
    low, high = exact_interval(r, n)
    range_low, range_high = expected_range(r, n)
    x = np.linspace(-.2, .9995, 3000)

    def density_r(r_pop):
        return density_z(np.arctanh(x), n, r_pop) / (1 - x * x)

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(11, 8.6), sharex=True)
    for limit, color, tail in ((low, BLUE, x >= r), (high, RED, x <= r)):
        top.plot(x, density_r(limit), color=color)
        top.fill_between(x, density_r(limit), where=tail, color=color, alpha=.3, lw=0)
    top.axvline(r, color=BLACK, lw=3)
    top.text(r - .012, 8.6, "Observed $r$ = %.2f" % r, ha="right", fontweight="bold")
    top.text(-.19, 2.5, "Distribution of $r$ if\n%s = %.3f (lower limit)" % (POP, low), color=BLUE)
    top.text(.688, 7.9, "Distribution of $r$ if\n%s = %.3f\n(upper limit)" % (POP, high),
             color=RED, ha="right", va="top")
    top.set_title("a. Observed correlation, unknown population correlation: confidence interval",
                  loc="left", fontsize=16, fontweight="bold")
    bottom.plot(x, density_r(r), color=GREEN)
    bottom.fill_between(x, density_r(r), where=(x >= range_low) & (x <= range_high),
                        color=GREEN, alpha=.25, lw=0)
    bottom.axvline(r, color=BLACK, lw=3, ls=(0, (3, 1.6)))
    bottom.text(r - .012, 8.6, "Assumed %s = %.2f" % (POP, r), ha="right", fontweight="bold")
    bottom.text(-.19, 2.5, "Distribution of $r$ if %s = %.2f\n95%% of samples: %.3f to %.3f"
                % (POP, r, range_low, range_high), color=GREEN)
    bottom.set_title("b. Assumed population correlation, unknown sample: distribution of future results",
                     loc="left", fontsize=16, fontweight="bold")
    bottom.set_xlabel("Sample correlation $r$")
    for ax in (top, bottom):
        ax.set_ylim(0, 9.6)
        ax.set_xlim(-.2, 1)
        ax.set_ylabel("Probability density")
    fig.tight_layout(h_pad=2)
    fig.savefig(filename, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
        "font.size": 15, "axes.linewidth": 1.6, "axes.spines.top": False, "axes.spines.right": False,
        "xtick.major.width": 1.6, "ytick.major.width": 1.6, "lines.linewidth": 3.6,
        "mathtext.fontset": "custom", "mathtext.it": "sans:italic", "mathtext.rm": "sans"})
    print_results()
    draw_error_rates("error_rates_fisher_z.png")
    draw_observed_and_assumed("observed_and_assumed.png")
