# Project Report

**1. Project purpose**  

The script fetches crypto market data from CoinGecko, saves a CSV snapshot, generates a short summary of the top 10 gainers/losers over 24h, and emails that CSV and summary daily at a scheduled time.   


**2. What the script currently does**  

Requests market data via CoinGecko public API (/coins/markets) using requests.   

Builds a pandas DataFrame with selected fields and a timestamp, finds top 10 positive/negative movers, writes a dated CSV.   

Uses smtplib to email the CSV and summary to the configured recipient.   

Uses schedule to run get_crypto_data() every day at 03:45 inside a while True loop.   


**3. Strengths**  

- Straightforward ETL flow: Extract → Transform (filter/select) → Load (CSV + email).  

- Uses pandas for tabular handling (easy to extend for analytics). 

- Built-in scheduling for daily runs using schedule.   


