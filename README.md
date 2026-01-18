# SEO Audit - Small Business

A comprehensive SEO audit tool for small business websites. This project analyzes key SEO metrics and generates actionable recommendations.

## Features

- ✅ Analyze website pages from CSV data
- ✅ Calculate SEO metrics (page speed, backlinks, content length)
- ✅ Generate comprehensive audit reports
- ✅ Provide actionable recommendations
- ✅ Mobile-friendly compliance checking
- ✅ Create visual charts and graphs

## Files Included

- `sample_website_data.csv` - Sample website data for analysis
- `seo_audit_basic.py` - Main audit script
- `seo_audit_report.json` - Generated audit report (JSON format)
- `seo_scores.png` - SEO scores visualization
- `page_speeds.png` - Page speed visualization
- `backlinks.png` - Backlinks visualization
- `mobile_friendly.png` - Mobile friendly distribution
- `requirements.txt` - Python dependencies
- `insights_and_observations.md` - Key findings and observations
- `README.md` - This file

## Installation

1. Navigate to the folder:
   ```bash
   cd SEO_Audit_Complete
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the audit script:
```bash
python seo_audit_basic.py
```

This will:
- Read the sample website data from `sample_website_data.csv`
- Analyze SEO metrics
- Generate a structured JSON report in `seo_audit_report.json`
- Display results in the console as a formatted report
- Create visual charts (PNG files) for key metrics

## Data Format

The CSV file should contain the following columns:
- `URL`: Website page URL
- `Title`: Page title tag
- `Meta Description`: Meta description
- `H1`: Page H1 heading
- `Content Length`: Words on page
- `Mobile Friendly`: Yes/No
- `Page Speed (seconds)`: Load time
- `Backlinks`: Number of backlinks

## Requirements

- Python 3.7+
- pandas

## Output

The script generates a comprehensive report with:
- Summary statistics (total pages, averages, scores)
- Individual page analysis (detailed metrics per page)
- Actionable recommendations (issues to fix)
- Visual charts: SEO scores, page speeds, backlinks, and mobile-friendly distribution

Output is provided in both JSON format (for programmatic use) and formatted text display. Visualizations are saved as PNG files.

---
*All-in-one SEO audit folder for small businesses*
