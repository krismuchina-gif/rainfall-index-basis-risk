import numpy as np, pandas as pd

def simulate(n=30, seed=7):
    rng = np.random.default_rng(seed)
    rain = rng.gamma(shape=14, scale=19, size=n)            # seasonal rainfall (mm), mean ~266
    shortfall = np.clip((260 - rain) / 110, 0, 1)            # true drought stress
    loss = np.clip(0.9*shortfall + rng.normal(0, 0.12, n), 0, 1)  # farm yield loss (share); noise = basis risk
    return pd.DataFrame({"season": np.arange(1994, 1994+n), "rain_mm": rain.round(1), "yield_loss": loss.round(3)})

def payout(rain, trigger, exit_):
    return np.clip((trigger - rain) / (trigger - exit_), 0, 1)

def basis_stats(df, trigger, exit_, loss_cut=0.2):
    p = payout(df.rain_mm.values, trigger, exit_)
    l = df.yield_loss.values
    missed = ((l >= loss_cut) & (p == 0)).sum()          # loss, no payout
    false_pay = ((l < loss_cut) & (p > 0)).sum()          # payout, no real loss
    corr = np.corrcoef(p, l)[0,1] if p.std() > 0 else np.nan
    rmse = np.sqrt(np.mean((p - l)**2))
    return dict(trigger=trigger, exit=exit_, premium_rate=p.mean(), corr=corr, rmse=rmse, missed=int(missed), false_pay=int(false_pay))

def calibrate(df, exit_=150):
    rows = [basis_stats(df, t, exit_) for t in range(180, 331, 10)]
    return pd.DataFrame(rows)
