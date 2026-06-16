# AI Resource Estimator

## Project Overview
A professional cost-governance tool for quantifying LLM and vision model overhead. This engine allows organizations to predict and audit their AI resource utilization before and after model invocation.

## The Strategy
Scaling Generative AI solutions often leads to unpredictable API costs. The **AI Resource Estimator** provides a technical layer for:
- **Pre-invocation Forecasting**: Estimating token and character counts based on payloads.
- **Multi-modal Support**: Calculating costs for text, audio, and visual (tile-based) processing.
- **Observability**: Exporting structured usage logs for downstream analytical dashboards.

## Technical Highlights
- **Modular Tokenization**: Robust support for `tiktoken` with built-in fallbacks for environment independence.
- **Unit Complexity Estimation**: Unique logic for calculating "visual tiles" required for high-detail vision analysis.
- **Professional Log Formatting**: High-readability CLI output for operational monitoring.

## Usage
```bash
python ai_usage_estimator.py
```

## Configuration
Rates and model identifiers are managed via `RESOURCE_RATES` in the main script, and can be overridden by environment variables.
