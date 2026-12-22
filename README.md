# AdVision — AWS-Powered Advertising Analytics

AdVision is an advertising analytics project that simulates digital marketing activity and streams the generated event data to **Amazon Data Firehose** for downstream storage and analysis.

The data generator produces advertising and website engagement metrics such as impressions, clicks, conversions, ad spend, revenue, bounce rate, session duration, device type, campaign, traffic source, and visitor location. This provides a sample event stream that can be used to build an analytics pipeline and monitor campaign performance.

> **Repository note:** The repository currently contains `Data_Creation.py`, an architecture presentation (`AWS AdVision.pptx`), and a pipeline image (`pipeline.jpg`). This README documents the behavior verified in the Python script. Update the architecture and dashboard sections below to match the exact services and outputs shown in the presentation.

## Project highlights

- **Synthetic data generation:** Creates realistic-looking, randomized advertising and web-traffic records.
- **Streaming ingestion:** Sends records continuously to an Amazon Data Firehose delivery stream using the AWS SDK for Python (`boto3`).
- **Marketing metrics:** Generates impressions, clicks, conversions, ad spend, revenue, bounce rate, session duration, page views, and unique visitors.
- **Campaign dimensions:** Includes campaign name, source/medium, device type, and visitor location for segmentation.
- **Time-aware records:** Generates date and timestamp fields, using the `Asia/Kolkata` timezone for the time field.

## Data fields

| Field | Description |
|---|---|
| `date` | Date associated with the generated record |
| `timestamp` | Local time in `Asia/Kolkata` |
| `page_views` | Simulated page-view count |
| `unique_visitors` | Simulated unique visitor count |
| `ad_spend` | Advertising spend |
| `impressions` | Number of ad impressions |
| `clicks` | Number of ad clicks |
| `conversions` | Number of conversions |
| `revenue` | Simulated revenue associated with conversions |
| `bounce_rate` | Simulated bounce rate |
| `session_duration` | Session duration in seconds |
| `pages_per_session` | Average pages per session |
| `device_type` | Mobile, Desktop, or Tablet |
| `source_medium` | Traffic source/medium |
| `campaign_name` | Campaign identifier |
| `location` | Simulated visitor country |

The script generates these values randomly; they are **synthetic data, not live advertising-platform measurements**.

## Architecture (verified portion)

```text
Python data generator
        |
        | boto3 put_record()
        v
Amazon Data Firehose
        |
        v
Configured Firehose destination
(e.g. an S3 destination, if configured in AWS)
        |
        v
Downstream storage, transformation,
querying, and visualization
```

The exact Firehose destination and any downstream AWS analytics or visualization services should be documented from the AWS architecture in `AWS AdVision.pptx`. The Python script itself confirms the Firehose ingestion step, but does not define the delivery-stream destination.

## Repository structure

```text
AdVision/
├── Data_Creation.py     # Generates synthetic advertising records and streams them
├── pipeline.jpg         # Pipeline architecture image
├── AWS AdVision.pptx    # Project architecture / presentation
└── README.md
```

## Technology stack

- **Python** — synthetic event generation
- **boto3** — AWS SDK for Python
- **Amazon Data Firehose** — managed streaming data delivery
- **python-dotenv** — environment-variable loading
- **pytz** — timezone handling

## Prerequisites

- Python 3.8+
- An AWS account
- An Amazon Data Firehose delivery stream
- AWS credentials with permission to write records to the configured delivery stream

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Adarsh-Ambastha/AdVision.git
   cd AdVision
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv

   # macOS / Linux
   source .venv/bin/activate

   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   ```

3. Install the Python dependencies:

   ```bash
   pip install boto3 python-dotenv pytz
   ```

4. Configure AWS credentials securely. Prefer an AWS profile or environment variables rather than placing credentials in source code. For example:

   ```bash
   export AWS_ACCESS_KEY_ID="your-access-key"
   export AWS_SECRET_ACCESS_KEY="your-secret-key"
   export AWS_DEFAULT_REGION="ap-south-1"
   ```

   On Windows PowerShell:

   ```powershell
   $env:AWS_ACCESS_KEY_ID="your-access-key"
   $env:AWS_SECRET_ACCESS_KEY="your-secret-key"
   $env:AWS_DEFAULT_REGION="ap-south-1"
   ```

5. Ensure the delivery stream name in `Data_Creation.py` matches an existing Firehose delivery stream in the selected AWS region.

6. Run the generator:

   ```bash
   python Data_Creation.py
   ```

The script continuously generates a record, sends it to Firehose, and waits approximately one second before generating the next record. Stop it with `Ctrl+C`.

## Security and configuration note

The current script defines AWS credential variables directly in the source file, while also loading `.env`. **Do not commit real AWS credentials to GitHub.** If real credentials have ever been committed, rotate/revoke them in AWS and remove them from the repository history. Use environment variables, an AWS CLI profile, or an IAM role instead.

For a cleaner configuration, read the stream name and AWS region from environment variables, and let `boto3` obtain credentials from its standard credential chain.

## Potential derived marketing KPIs

The generated fields can be used to calculate common campaign metrics:

- **Click-through rate (CTR):** `clicks / impressions * 100`
- **Cost per click (CPC):** `ad_spend / clicks`
- **Conversion rate:** `conversions / clicks * 100`
- **Return on ad spend (ROAS):** `revenue / ad_spend`

Guard against division by zero when calculating these metrics. These are suggested calculations; the current generator returns the underlying fields and has the KPI calculations commented out.

## Future improvements

- Move AWS configuration entirely to environment variables or IAM roles.
- Add schema validation and structured error handling for failed Firehose writes.
- Make event-generation rates and campaign distributions configurable.
- Add explicit KPI calculations and data-quality checks.
- Document the configured Firehose destination and any downstream AWS processing, query, and dashboard services.
- Add sample output and screenshots of the final analytics dashboard, if available.

## Author

**Adarsh Ambastha**

[GitHub Repository](https://github.com/Adarsh-Ambastha/AdVision)
