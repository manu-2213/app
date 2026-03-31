import numpy as np
import pandas as pd
import os
import time


def generate_regression_dataset(
    n_samples: int = 1000,
    n_predictors: int = 10,
    difficulty: int = 1,             # 1 (easy), 2 (medium), 3 (hard)
    multicollinearity: float = 0.0,  # 0.0 (none) to 1.0 (extreme)
    noise: float = 0.1,              # baseline noise level (0–1 scale)
    random_state: int = 42,
    output_path: str = None,         # if set, saves CSV to this path
) -> pd.DataFrame:
    """
    Generate a synthetic regression dataset for ML hackathons.

    Difficulty controls BOTH:
      - Non-linearity & feature interactions (signal complexity)
      - Heteroscedastic noise, outliers, and leverage points (data nastiness)

    Parameters
    ----------
    n_samples         : Number of rows.
    n_predictors      : Number of input features.
    difficulty        : 1 = linear + homoscedastic noise
                        2 = non-linear + interactions + mild heteroscedasticity + outliers
                        3 = heavy non-linearity + high-order interactions + strong
                            heteroscedasticity + outliers + irrelevant noisy features
    multicollinearity : Fraction of features that are near-linear combos of others (0–1).
    noise             : Baseline Gaussian noise std (scaled relative to signal std).
    random_state      : Reproducibility seed.
    output_path       : File path to export as CSV (e.g. "dataset.csv").

    Returns
    -------
    pd.DataFrame with columns [feature_0 … feature_{n-1}, target]
    """
    print(f"[DEBUG] Starting generate_regression_dataset: n_samples={n_samples}, n_predictors={n_predictors}, difficulty={difficulty}")
    start_time = time.time()
    
    rng = np.random.default_rng(random_state)

    # ------------------------------------------------------------------
    # 1. Generate base features (standard normal)
    # ------------------------------------------------------------------
    X = rng.standard_normal((n_samples, n_predictors))
    print(f"[DEBUG] Generated base features: {time.time() - start_time:.2f}s")

    # ------------------------------------------------------------------
    # 2. Inject multicollinearity
    # ------------------------------------------------------------------
    n_collinear = int(multicollinearity * n_predictors)
    if n_collinear > 0:
        source_cols = max(1, n_predictors - n_collinear)
        for i in range(n_collinear):
            src = rng.integers(0, min(source_cols, n_predictors // 2))
            corruption_std = max(0.05, 1 - multicollinearity)
            X[:, n_predictors - n_collinear + i] = (
                X[:, src] + rng.standard_normal(n_samples) * corruption_std
            )
    print(f"[DEBUG] Injected multicollinearity: {time.time() - start_time:.2f}s")

    # ------------------------------------------------------------------
    # 3. Define truly informative features
    #    Difficulty 3 adds extra irrelevant features by reducing n_informative
    # ------------------------------------------------------------------
    if difficulty == 3:
        n_informative = max(2, n_predictors // 3)   # only 1/3 of features matter
    elif difficulty == 2:
        n_informative = max(2, n_predictors // 2)   # half matter
    else:
        n_informative = max(2, int(n_predictors * 0.75))  # most matter

    weights = rng.uniform(0.5, 2.0, size=n_informative)
    weights *= rng.choice([-1, 1], size=n_informative)

    # ------------------------------------------------------------------
    # 4. Build signal (difficulty controls shape)
    # ------------------------------------------------------------------
    signal = X[:, :n_informative] @ weights   # linear base (all difficulties)

    if difficulty >= 2:
        # Pairwise interactions between first 4 informative features
        n_interact = min(4, n_informative)
        for i in range(n_interact - 1):
            w = rng.uniform(0.5, 1.5)
            signal += w * X[:, i] * X[:, i + 1]

        # Quadratic term on the most important feature
        signal += rng.uniform(0.5, 1.5) * X[:, 0] ** 2

    if difficulty >= 3:
        # Sinusoidal non-linearities
        signal += 2.0 * np.sin(np.pi * X[:, 0]) + 1.5 * np.cos(X[:, 1])

        # Three-way interaction
        if n_informative >= 3:
            signal += rng.uniform(0.3, 0.8) * X[:, 0] * X[:, 1] * X[:, 2]

        # Exponential term (clipped to avoid blow-up)
        signal += 0.5 * np.clip(np.exp(0.4 * X[:, 2]), -10, 10)

    signal_std = np.std(signal) + 1e-8
    print(f"[DEBUG] Built signal: {time.time() - start_time:.2f}s")

    # ------------------------------------------------------------------
    # 5. Build noise (difficulty controls heteroscedasticity & outliers)
    # ------------------------------------------------------------------
    base_noise_std = noise * signal_std * 2.5  # Increased multiplier for more volatility

    if difficulty == 1:
        # Homoscedastic Gaussian noise
        noise_term = rng.standard_normal(n_samples) * base_noise_std

    elif difficulty == 2:
        # Heteroscedastic: noise grows with |signal|
        het_scale = base_noise_std * (1 + 0.8 * np.abs(signal) / signal_std)
        noise_term = rng.standard_normal(n_samples) * het_scale

        # 5% outliers — larger spikes for volatility
        n_out = max(1, int(0.05 * n_samples))
        out_idx = rng.choice(n_samples, size=n_out, replace=False)
        noise_term[out_idx] += rng.choice([-1, 1], size=n_out) * rng.uniform(5, 10, size=n_out) * signal_std

    else:  # difficulty == 3
        # Strong heteroscedasticity: noise proportional to signal squared
        het_scale = base_noise_std * (1 + 1.2 * np.abs(signal) / signal_std) ** 1.5
        noise_term = rng.standard_normal(n_samples) * het_scale

        # 8% outliers — extreme spikes for volatility
        n_out = max(1, int(0.08 * n_samples))
        out_idx = rng.choice(n_samples, size=n_out, replace=False)
        noise_term[out_idx] += rng.choice([-1, 1], size=n_out) * rng.uniform(8, 15, size=n_out) * signal_std

        # High-leverage points: extreme X values for 2% of rows
        n_lev = max(1, int(0.02 * n_samples))
        lev_idx = rng.choice(n_samples, size=n_lev, replace=False)
        col = rng.integers(0, n_informative)
        X[lev_idx, col] = rng.uniform(4, 8, size=n_lev) * rng.choice([-1, 1], size=n_lev)

    target = signal + noise_term + 100
    print(f"[DEBUG] Generated target: {time.time() - start_time:.2f}s")

    # ------------------------------------------------------------------
    # 6. Assemble DataFrame and shuffle
    # ------------------------------------------------------------------
    feature_names = [f"col_{i}" for i in range(n_predictors)]
    df = pd.DataFrame(X, columns=feature_names)
    print(f"[DEBUG] Created DataFrame: {time.time() - start_time:.2f}s")
    
    # Scale target to $80-$400 price range with higher noise for volatility
    # Normalize to 0-1, then scale to 80-400
    target_min, target_max = target.min(), target.max()
    target_normalized = (target - target_min) / (target_max - target_min + 1e-8)
    
    # Scale to $80-$400 range
    price_min, price_max = 80, 400
    df["target"] = price_min + target_normalized * (price_max - price_min)
    print(f"[DEBUG] Scaled target: {time.time() - start_time:.2f}s")
    
    df = df.sample(frac=1, random_state=random_state).reset_index(drop=True)
    print(f"[DEBUG] Shuffled DataFrame: {time.time() - start_time:.2f}s")

    # ------------------------------------------------------------------
    # 7. Save to CSV
    # ------------------------------------------------------------------
    if output_path:
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"Saved: {output_path}  |  shape={df.shape}")

    print(f"[DEBUG] Finished generate_regression_dataset: {time.time() - start_time:.2f}s")
    return df


# ----------------------------------------------------------------------
# Train / test split — test is exactly ONE observation (no target)
# The held-out target is saved separately for organiser scoring only.
# ----------------------------------------------------------------------
def split_train_test_single(
    df: pd.DataFrame,
    random_state: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, float]:
    """
    Split a dataset into:
      - train : all rows except one, WITH target column
      - test  : exactly 1 row, WITHOUT target column  (given to contestants)
      - answer: the true target value for the held-out row (kept by organisers)

    Returns (train_df, test_df, true_target_value)
    """
    print(f"[DEBUG] split_train_test_single called on dataset shape {df.shape}")
    rng = np.random.default_rng(random_state)
    test_idx = int(rng.integers(0, len(df)))

    test_row  = df.iloc[[test_idx]].copy()
    train_df  = df.drop(index=test_idx).reset_index(drop=True)

    true_target = float(test_row["target"].iloc[0])
    test_df = test_row.drop(columns=["target"]).reset_index(drop=True)

    return train_df, test_df, true_target


# ----------------------------------------------------------------------
# Hackathon suite generator
# ----------------------------------------------------------------------
def generate_hackathon_suite(output_dir: str = "hackathon_data") -> dict:
    """
    Generate 9 regression datasets for a hackathon.

    For each dataset three files are produced:
      {name}_train.csv   — training data (features + target)
      {name}_test.csv    — single observation to predict (features only)
      {name}_answer.csv  — true target + 90% CI bounds for scoring (organisers only)

    Sample sizes range from 30 to 20 000 across datasets so contestants
    must adapt to both data-rich and data-scarce regimes.

    Returns a dict of {name: {"train": df, "test": df, "answer": float}}
    """
    configs = [
        # ------------------------------------------------------------------
        # EASY  difficulty=1 — linear signal, homoscedastic noise
        # ------------------------------------------------------------------

        # Huge sample, tiny feature space — near-trivial, builds confidence
        dict(name="stock_1",
             n_samples=20_000, n_predictors=5,  difficulty=1, multicollinearity=0.0, noise=0.05),

        # Decent sample, mild collinearity — straightforward feature selection
        dict(name="stock_2",
             n_samples=1_500,  n_predictors=15, difficulty=1, multicollinearity=0.4, noise=0.08),

        dict(name="stock_3",
             n_samples=30,     n_predictors=4,  difficulty=1, multicollinearity=0.1, noise=0.12),

        # ------------------------------------------------------------------
        # MEDIUM  difficulty=2 — quadratic + interactions + heteroscedasticity
        # ------------------------------------------------------------------

        dict(name="stock_4",
             n_samples=10_000, n_predictors=12, difficulty=2, multicollinearity=0.1, noise=0.15),

        dict(name="stock_5",
             n_samples=800,    n_predictors=20, difficulty=2, multicollinearity=0.55, noise=0.20),

        dict(name="stock_6",
             n_samples=120,    n_predictors=8,  difficulty=2, multicollinearity=0.3, noise=0.35),

        # ------------------------------------------------------------------
        # HARD  difficulty=3 — sine/exp/3-way interactions + outliers + leverage
        # ------------------------------------------------------------------

        dict(name="stock_7",
             n_samples=20_000, n_predictors=25, difficulty=3, multicollinearity=0.2, noise=0.30),

        dict(name="stock_8",
             n_samples=2_000,  n_predictors=25, difficulty=3, multicollinearity=0.65, noise=0.40),

        dict(name="stock_9",
             n_samples=60,     n_predictors=20, difficulty=3, multicollinearity=0.6, noise=0.60),
    ]

    results  = {}
    answers  = []   # collected for the organiser answer sheet

    print(f"Generating hackathon suite → '{output_dir}/'")
    print(f"{'Name':<30} {'Train rows':>10} {'# Features':>10} {'True target':>12}")
    print("-" * 67)

    for cfg in configs:
        name = cfg.pop("name")
        print(f"[DEBUG] Starting dataset: {name}")
        cfg_copy = cfg.copy()
        
        # Generate full dataset (n_samples includes the one test row)
        df = generate_regression_dataset(**cfg, random_state=42)

        # Split off single test observation
        train_df, test_df, true_target = split_train_test_single(df, random_state=42)
        print(f"[DEBUG] Split {name}: train_shape={train_df.shape}, true_target={true_target:.4f}")

        # Naive 90% prediction interval based on training residuals
        # (organisers use this as a baseline; contestants should beat it)
        residual_std = float(train_df["target"].std())
        ci_low  = round(true_target - 1.645 * residual_std, 4)
        ci_high = round(true_target + 1.645 * residual_std, 4)

        # Save files
        os.makedirs(output_dir, exist_ok=True)
        train_path  = os.path.join(output_dir, f"{name}_train.csv")
        test_path   = os.path.join(output_dir, f"{name}_test.csv")

        train_df.to_csv(train_path, index=False)
        test_df.to_csv(test_path,  index=False)
        print(f"[DEBUG] Saved files for {name}: train={train_path}, test={test_path}")

        results[name] = {"train": train_df, "test": test_df, "answer": true_target}
        answers.append({
            "dataset":          name,
            "true_target":      round(true_target, 4),
            "baseline_ci_low":  ci_low,
            "baseline_ci_high": ci_high,
            "train_rows":       len(train_df),
            "n_features":       train_df.shape[1] - 1,
        })

        print(f"{name:<30} {len(train_df):>10} {train_df.shape[1]-1:>10} {true_target:>12.4f}")

    # Save organiser-only answer sheet
    answer_df = pd.DataFrame(answers)
    answer_path = os.path.join(output_dir, "_ORGANISER_ANSWERS.csv")
    answer_df.to_csv(answer_path, index=False)
    print(f"[DEBUG] Saved organiser answer sheet: {answer_path}")

    print("-" * 67)
    print(f"Done. Files saved to '{output_dir}/'")
    print(f"  *  {len(configs)*2} contestant files  (*_train.csv, *_test.csv)")
    print(f"  *  Organiser answer sheet → _ORGANISER_ANSWERS.csv")
    return results


# ----------------------------------------------------------------------
# Example usage
# ----------------------------------------------------------------------
if __name__ == "__main__":
    print("[DEBUG] Script started")
    start = time.time()

    # --- Single dataset with manual split ---
    print("[DEBUG] Generating single dataset for test")
    df = generate_regression_dataset(
        n_samples=800,
        n_predictors=10,
        difficulty=2,
        multicollinearity=0.3,
        noise=0.2,
    )
    train, test, answer = split_train_test_single(df)
    print(f"Train shape : {train.shape}")
    print(f"Test row    : {test.to_dict(orient='records')}")
    print(f"True target : {answer:.4f}")
    print(f"[DEBUG] Single dataset completed in {time.time() - start:.2f}s")

    # --- Full hackathon suite ---
    print("[DEBUG] Starting full hackathon suite")
    suite = generate_hackathon_suite(output_dir="hackathon_data")
    print(f"[DEBUG] Full script completed in {time.time() - start:.2f}s")