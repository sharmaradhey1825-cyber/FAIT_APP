# FAIT - Forensic Accounting Investigation Tool (Streamlit)

This is a ready-to-run Streamlit application for basic forensic accounting tests:
- Ratio Analysis
- Benford's Law
- Trend / Anomaly Detection
- PDF report generation

## How to run (recommended: use Anaconda)
```bash
conda create -n fait python=3.12
conda activate fait
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- Upload an Excel or CSV with common financial columns (Revenue, Net Income, Current Assets, etc.).
- The app is intentionally permissive in column names but best results come from standard columns.
