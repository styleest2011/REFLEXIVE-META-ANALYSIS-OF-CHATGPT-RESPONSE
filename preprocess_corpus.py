"""
Preprocess scholarly metadata corpus for reflexive meta-analysis.
Author: [Abiodun Esther]
Date: 2025
"""

import pandas as pd

# Load dataset
df = pd.read_csv("../data/LLM.csv")

# Standardize text fields
for col in ['Title', 'Authors', 'Venue']:
    df[col] = df[col].astype(str).str.strip().str.replace(r'\s+', ' ', regex=True)

# Remove duplicates based on title and DOI
df.drop_duplicates(subset=['Title', 'DOI'], keep='first', inplace=True)

# Create topic tags
df['Tags'] = df['Title'].str.lower().apply(lambda x: 
    'bias' if 'bias' in x else 
    'hallucination' if 'hallucination' in x else 
    'ethics' if 'ethic' in x else 
    'general')

# Save cleaned corpus
df.to_csv("../data/LLM_cleaned.csv", index=False)

print("✅ Corpus preprocessing complete. Cleaned dataset saved as LLM_cleaned.csv")
