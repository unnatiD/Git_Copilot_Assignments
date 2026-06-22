# ETL Review Checklist

Review the ETL pipeline using the following checklist:

## 1. Architecture
- Is the project modular (config, schema, transform separation)?
- Is logic properly separated by responsibility?

## 2. Data Cleaning
- Are null values handled properly?
- Are duplicates removed?
- Are invalid numeric values filtered?

## 3. Data Consistency
- Are string values normalized?
- Is schema validation performed before transformation?

## 4. Code Quality
- Is .copy() used after filtering?
- Is SettingWithCopyWarning avoided?
- Is code reusable and clean?

## 5. Improvements
Suggest improvements in:
- Performance
- Logging (replace print statements)
- Validation layer
- Test coverage