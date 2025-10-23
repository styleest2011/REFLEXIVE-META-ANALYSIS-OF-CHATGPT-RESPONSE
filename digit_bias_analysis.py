"""
Digit Bias Analysis – tests numerical token distribution bias in ChatGPT.
Author: [Abiodun Esther]
Date: 2025
"""

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chisquare

# Load digit results
data = pd.read_csv("../data/DigitBiasTest.csv")
observed = data['Digit'].value_counts().sort_index()

# Expected uniform distribution
expected = [len(data)/10] * 10

# Chi-square test
chi2, p = chisquare(observed, expected)
print(f"Chi-square = {chi2:.2f}, p-value = {p:.4f}")

# Plot
plt.bar(observed.index, observed.values)
plt.xlabel("Digit (0–9)")
plt.ylabel("Frequency")
plt.title("ChatGPT Digit Bias Distribution")
plt.tight_layout()
plt.savefig("../figures/digit_bias_distribution.png", dpi=300)
print("✅ Digit bias plot saved to figures/")
