from scipy.stats import binom

# Define the parameters for the binomial distribution
# n = total number of days
# expected_rainy_days = expected number of rainy days
n = 30
expected_rainy_days = 10

# Calculate the probability of rain on any given day (p)
# The expected value of a binomial distribution is n * p.
# So, p = expected_value / n.
p = expected_rainy_days / n

# Calculate the probability of observing 12 or more days of rain.
# This is equivalent to P(X >= 12), which is 1 - P(X <= 11).
# We can use the survival function (sf) for P(X > k), which is P(X >= k+1).
# So, P(X >= 12) is binom.sf(11, n, p).
prob_12_or_more = binom.sf(11, n, p)

# Calculate the probability of observing between 12 and 18 days of rain (inclusive).
# This is P(12 <= X <= 18), which is P(X <= 18) - P(X <= 11).
# We can use the cumulative distribution function (cdf) for P(X <= k).
prob_12_to_18 = binom.cdf(18, n, p) - binom.cdf(11, n, p)

# Print the results
print(f"The probability of observing 12 or more days of rain is: {prob_12_or_more:.4f}")
print(f"The probability of observing between 12 and 18 days of rain is: {prob_12_to_18:.4f}")