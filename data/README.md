# Course datasets: provenance and licences

Every dataset here is redistributed under its original licence, with attribution. Lectures and
tutorials load these copies when they are available and otherwise download the original from the
source listed below.

## `bikeshare_day.csv`

- **What:** daily bike rentals from Capital Bikeshare, Washington D.C., 1 January 2011 to
  31 December 2012 (731 days), with calendar and weather information.
- **Source:** UCI Machine Learning Repository, dataset 275 "Bike Sharing" (Fanaee-T 2013),
  <https://doi.org/10.24432/C5W894>. This is `day.csv` from the original zip, unchanged and
  renamed.
- **Licence:** CC BY 4.0. The dataset authors ask that you cite: Fanaee-T, H. and Gama, J. (2013),
  "Event labeling combining ensemble detectors and background knowledge", *Progress in Artificial
  Intelligence* 2(2–3), 113–127, <https://doi.org/10.1007/s13748-013-0040-3>.
- **SHA-256:** `a6bcf826782d3c0fbfdcbeead17cd0884185a0dafe8ff10cd48a874ee7ba18be`
- **Data notes:**
  - According to the dataset's Readme, `temp` is °C divided by 41, `atemp` (feels-like) is °C
    divided by 50, `hum` is humidity divided by 100 and `windspeed` is divided by 67. Course code
    multiplies them back.
  - **Season codes:** the Readme labels them 1 = spring, 2 = summer, 3 = fall, 4 = winter, but the
    dates in the file show code 1 = 21 Dec to 20 Mar, 2 = 21 Mar to 20 Jun, 3 = 21 Jun to 22 Sep and
    4 = 23 Sep to 20 Dec. Course code therefore uses 1 = winter, 2 = spring, 3 = summer, 4 = fall.
  - `weathersit` = 4 (heavy rain/snow) never occurs in the daily file.

## `real_estate_valuation.csv`

- **What:** 414 property transactions in Sindian District, New Taipei City, Taiwan, 2012–2013:
  price per unit area, transaction date, house age, distance to the nearest MRT (metro) station,
  number of convenience stores within walking distance, latitude and longitude.
- **Source:** UCI Machine Learning Repository, dataset 477 "Real Estate Valuation" (Yeh 2018),
  <https://doi.org/10.24432/C5J30W>. Converted from the original `.xlsx` to CSV; values and column
  names are unchanged.
- **Licence:** CC BY 4.0. Cite: Yeh, I.-C. and Hsu, T.-K. (2018), "Building real estate valuation
  models with comparative approach through case-based reasoning", *Applied Soft Computing* 65,
  260–271, <https://doi.org/10.1016/j.asoc.2018.01.029>.
- **SHA-256:** `e0074220e235164e8fe010e055a94a4aed8bf484e0e33d7f8efc65e1b6a48b5e`
- **Units (from the UCI description):**
  - transaction date is a decimal year (2013.250 = March 2013)
  - house age is in years
  - distance to MRT is in metres
  - price is in units of 10,000 New Taiwan Dollars per ping (1 ping ≈ 3.3 m²)
