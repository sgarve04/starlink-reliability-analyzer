# Starlink Reliability Data Pipeline

A modular, config-driven pipeline designed to automate the analysis of manufacturing test logs. This tool aggregates production data, performs reliability statistical analysis, and generates visualization reports.

## Key Features
- **Config-Driven Architecture**: Easily add/remove metrics via `config.json` without modifying core logic.
- **Modular Registry**: New reliability metrics can be registered via a function dictionary.
- **Robustness**: Includes error handling to manage data inconsistencies during batch processing.

## Tech Stack
- Python 3.9+
- Pandas (Data manipulation)
- Matplotlib (Visual reporting)

## Usage
1. Ensure your test log files are in the `starlink_data/` directory.
2. Update `config.json` with the desired metrics.
3. Run `python3 analyze_data.py` to generate reports.

## Project Structure
- `analyze_data.py`: The core engine that processes data and generates visualizations.
- `config.json`: Configuration file to define active metrics and data paths.
- `generate_test_data.py`: Utility script to simulate production logs for testing.
