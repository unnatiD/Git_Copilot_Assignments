# Copilot Instructions - ETL Pipeline Project

## Goal
Build and maintain clean, modular ETL pipelines for orders data.

## Architecture Rules
- Follow ETL structure: Extract → Transform → Load
- Keep transformation logic inside transform.py
- Keep configuration in config.py
- Keep schema validation in schema.py

## Data Rules
- Handle null values safely
- Remove duplicates explicitly
- Normalize string columns (trim + title case)
- Filter invalid numeric values (quantity <= 0)

## Code Quality Rules
- Use pandas best practices (.copy() after filtering)
- Avoid SettingWithCopyWarning
- No hardcoded values in transform logic
- Use reusable functions only

## Output Rules
- Return cleaned DataFrame
- Avoid excessive print statements
- Ensure pipeline is testable with pytest