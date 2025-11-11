import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
import email.encoders
import schedule
import time
import requests
from datetime import datetime
import pandas as pd


def send_mail(subject, body, filename):
    smtp_server = "smtp.gmail.com"
    smtp_port = 465
    sender_mail = "adelajasamuel99@gmail.com"
    email_password = "kknj ntwv bqyz eume"
    receiver_mail = "adelajasamuel99@gmail.com"

    message = MIMEMultipart()
    message["From"] = sender_mail
    message["To"] = receiver_mail
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    with open(filename, "rb") as file:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(file.read())
        email.encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename='{filename}'")
        message.attach(part)

    try:
        with smtplib.SMTP(smtp_server, smtp_port, timeout=100000) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(sender_mail, email_password)
            server.sendmail(sender_mail, receiver_mail, message.as_string())
            print("Email sent successfully")
    except Exception as e:
        print(f"Unable to send email: {e}")


def get_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 250,
        "page": 1
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        print("Connection successful. Getting the data...")
        data = response.json()

        df = pd.DataFrame(data)
        df = df[[
            "id", "current_price", "market_cap", "price_change_percentage_24h",
            "high_24h", "low_24h", "ath", "atl"
        ]]

        today = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        df["time_stamp"] = today

        top_negative_10 = df.nsmallest(10, "price_change_percentage_24h")
        top_positive_10 = df.nlargest(10, "price_change_percentage_24h")

        file_name = f"crypto_data_{datetime.now().strftime("%Y%m%d")}.csv"
        df.to_csv(file_name, index=False)

        print(f"Data saved successfully as {file_name}")

        subject = f"Crypto Report for {today}"
        body = (f"""
            Good Morning\n\n
            Your crypto report is here\n\n
            Top 10 positive movers in last 24 hours:\n
            {top_positive_10[['id', 'price_change_percentage_24h']]}\n\n
            Top 10 negative movers in last 24 hours:\n
            {top_negative_10[['id', 'price_change_percentage_24h']]}\n\n
            Full report attached.\n\n
            Regards\n
        """
        )

        send_mail(subject, body, file_name)
    else:
        print(f"Connection failed. Error Code: {response.status_code}")


if __name__ == "__main__":

    # Scheduling the email
    schedule.every().day.at("03:45").do(get_crypto_data)

    while True:
        schedule.run_pending()
