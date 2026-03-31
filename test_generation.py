#!/usr/bin/env python3
"""Quick test to verify new data generation."""

import sys
sys.path.insert(0, '.')

from create_data import generate_regression_dataset, generate_hackathon_suite
import numpy as np

print("Testing single dataset generation...")
df = generate_regression_dataset(
    n_samples=100,
    n_predictors=5,
    difficulty=1,
    multicollinearity=0.0,
    noise=0.05,
)

print(f"\nDataset shape: {df.shape}")
print(f"Target min: ${df['target'].min():.2f}")
print(f"Target max: ${df['target'].max():.2f}")
print(f"Target mean: ${df['target'].mean():.2f}")
print(f"Target std: ${df['target'].std():.2f}")
print(f"\nSample values (first 10):")
print(df['target'].head(10).to_string())

print("\n" + "="*60)
print("Generating full hackathon suite...")
suite = generate_hackathon_suite()
print("\nDone!")
