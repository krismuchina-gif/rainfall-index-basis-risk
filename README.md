# Basis risk in a rainfall-index insurance product

An illustrative Python study of how trigger levels affect basis risk in a
rainfall-index insurance product. All data is simulated.

## Question
If a farmer is paid from a rainfall index, how often does the payout fail to
match the real loss, and how does the trigger level change that?

## Method
1. Simulate 30 seasons of rainfall (gamma distribution) and farm yield loss,
   with random noise representing local conditions the station misses.
2. Define a linear payout: zero above the trigger, full sum insured at or
   below the exit level (150 mm).
3. Test triggers from 180 to 330 mm and measure correlation, RMSE,
   loss seasons with no payout and payout seasons with no real loss.

## Result
A 250 mm trigger gave correlation of about 0.97, 1 missed-loss season and
3 payouts without a major loss. A 280 mm trigger removed the missed loss but
produced 13 no-loss payouts and raised expected payout from 27% to 36% of
the sum insured.

## Limitations
Simulated data, one weather station, a single risk driver, no pricing loads
and no reinsurance structure.

## Run it
pip install numpy pandas matplotlib jupyter
jupyter notebook basis_risk_rainfall_index.ipynb

## Next steps
Satellite rainfall and NDVI data, pricing loads, reinsurance layers and a
step-payout comparison.
