# Smart Notification Service

## Project Overview
A generic telemetry and automated reporting engine. It features an intelligent dashboard analyzer that extracts visual performance metrics and dispatches them via secure mail services.

## The Strategy
Modern operations require closing the loop between data visualization and stakeholder reporting. The **Smart Notification Service** strategy focuses on:
- **Vision-Enhanced Reporting**: Automating the "human" task of looking at a dashboard and writing a summary.
- **Secure Telemetry**: A modular architecture for logging service performance metrics with encrypted authentication.
- **Operational Efficiency**: Reducing the latency between anomaly detection and executive awareness.

## Technical Highlights
- **Encrypted Telemetry**: Features a custom JWT-based (or mock fallback) identity manager for secure data dispatch.
- **Multi-component Support**: Tracks metrics across different AI engines and visual processors in one unified log.
- **Automated Dispatch**: Integrated SMTP engine capable of sending rich-text reports based on analyze efficiency trends.

## Project Structure
- `modules/service_metrics.py`: The core telemetry and identity engine.
- `retail_demand_forecast/notification_engine.py`: The automated report generator and SMTP dispatcher.

## Usage
1. Configure `.env` with your SMTP and API settings.
2. Run telemetry log:
   ```bash
   python modules/service_metrics.py
   ```
3. Run reporting cycle:
   ```bash
   python retail_demand_forecast/notification_engine.py
   ```
