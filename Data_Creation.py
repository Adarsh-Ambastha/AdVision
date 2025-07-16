import boto3
from dotenv import load_dotenv
import os
import random
import json
import time
from datetime import datetime
import pytz


# Load environment variables from .env file
load_dotenv()

# AWS and Kinesis config
aws_access_key_id = 'Secrete key'
aws_secret_access_key = 'Secrete key'
stream_name = 'pulse-flow'

# Initialize Kinesis client
kinesis = boto3.client(
    'firehose',
    region_name='ap-south-1',
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key
)

india_tz = pytz.timezone('Asia/Kolkata')

def simulate_data():
    local_time = datetime.now(india_tz)

    date = datetime.utcnow().strftime('%Y-%m-%d')
    hour = datetime.utcnow().strftime('%H')

    ad_spend = round(random.uniform(100, 1000), 2)
    impressions = random.randint(1000, 10000)
    clicks = random.randint(50, 500)
    conversions = random.randint(5, 100)
    revenue = round(conversions * random.uniform(10, 50), 2)
    bounce_rate = round(random.uniform(20, 80), 2)
    session_duration = round(random.uniform(30, 300), 2)  # in seconds
    pages_per_session = round(random.uniform(1.0, 5.0), 2)

    return {
        "date":date,
        "timestamp": local_time.strftime('%H:%M:%S'),
        "page_views": random.randint(1000, 5000),
        "unique_visitors": random.randint(500, 3000),
        "ad_spend": ad_spend,
        "impressions": impressions,
        "clicks": clicks,
        # "CTR": round(clicks / impressions * 100, 2) if impressions else 0,
        # "CPC": round(ad_spend / clicks, 2) if clicks else 0,
        "conversions": conversions,
        # "conversion_rate": round(conversions / clicks * 100, 2) if clicks else 0,
        "revenue": revenue,
        # "ROI": round((revenue - ad_spend) / ad_spend * 100, 2) if ad_spend else 0,
        "bounce_rate": bounce_rate,
        "session_duration": session_duration,
        "pages_per_session": pages_per_session,
        "device_type": random.choice(["Mobile", "Desktop", "Tablet"]),
        "source_medium": random.choice(["google/organic", "facebook/paid", "direct", "linkedin/paid"]),
        "campaign_name": random.choice(["Campaign_A", "Campaign_B", "Campaign_C"]),
        "location": random.choice(["India", "USA", "Germany", "Brazil", "Australia"])
    }


# Continuously send data to Kinesis
count = 0
try:
    while True:
        data = simulate_data()
        print("Sending data:", data)

        response = kinesis.put_record(
            DeliveryStreamName=stream_name,
            Record={
                'Data': json.dumps(data) + '\n'  # newline is good practice for S3 targets
            }
        )

        print("Record sent. RecordId:", response['RecordId'])
        count += 1
        time.sleep(1)  # Pause 1 second between records

except KeyboardInterrupt:
    print(f"\nStopped after sending {count} records.")


