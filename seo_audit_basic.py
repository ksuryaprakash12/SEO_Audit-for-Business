import pandas as pd
import os
from datetime import datetime

data_path = 'sample_website_data.csv'
output_path = 'seo_audit_report.txt'

def analyze_seo_data(csv_file):
    """Analyze SEO metrics from CSV file"""
    try:
        df = pd.read_csv(csv_file)
        
        report = []
        report.append("=" * 60)
        report.append("SEO AUDIT REPORT - SMALL BUSINESS")
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("=" * 60)
        report.append("")
        
        report.append("SUMMARY STATISTICS")
        report.append("-" * 60)
        report.append(f"Total Pages Analyzed: {len(df)}")
        report.append(f"Mobile Friendly Pages: {(df['Mobile Friendly'] == 'Yes').sum()}/{len(df)}")
        report.append(f"Average Page Speed: {df['Page Speed (seconds)'].mean():.2f}s")
        report.append(f"Total Backlinks: {df['Backlinks'].sum()}")
        report.append(f"Average Content Length: {df['Content Length'].mean():.0f} words")
        report.append(f"Average Meta Description Length: {df['Meta Description'].str.len().mean():.0f} characters")
        
        df['SEO Score'] = 0
        df.loc[df['Mobile Friendly'] == 'Yes', 'SEO Score'] += 20
        df.loc[df['Page Speed (seconds)'] <= 2.5, 'SEO Score'] += 20
        df.loc[df['Backlinks'] >= 20, 'SEO Score'] += 20
        df.loc[df['Content Length'] >= 1500, 'SEO Score'] += 20
        df.loc[df['Meta Description'].str.len().between(120, 160), 'SEO Score'] += 20
        
        report.append(f"Average SEO Score: {df['SEO Score'].mean():.0f}/100")
        report.append("")
        
        report.append("PAGE ANALYSIS")
        report.append("-" * 60)
        for idx, row in df.iterrows():
            report.append(f"\nPage {idx + 1}: {row['URL']}")
            report.append(f"  Title: {row['Title']}")
            report.append(f"  Meta Description: {row['Meta Description']}")
            report.append(f"  H1: {row['H1']}")
            report.append(f"  Content Length: {row['Content Length']} words")
            report.append(f"  Mobile Friendly: {row['Mobile Friendly']}")
            report.append(f"  Page Speed: {row['Page Speed (seconds)']}s")
            report.append(f"  Backlinks: {row['Backlinks']}")
            report.append(f"  SEO Score: {row['SEO Score']}/100")
        
        report.append("")
        report.append("=" * 60)
        report.append("RECOMMENDATIONS")
        report.append("-" * 60)
        
        slow_pages = df[df['Page Speed (seconds)'] > 2.5]
        if len(slow_pages) > 0:
            report.append(f"[!] Optimize page speed for {len(slow_pages)} page(s) loading slower than 2.5s")
        
        low_backlinks = df[df['Backlinks'] < 20]
        if len(low_backlinks) > 0:
            report.append(f"[!] Build backlinks for {len(low_backlinks)} page(s) with fewer than 20 backlinks")
        
        short_content = df[df['Content Length'] < 1500]
        if len(short_content) > 0:
            report.append(f"[!] Expand content on {len(short_content)} page(s) with fewer than 1500 words")
        
        not_mobile = df[df['Mobile Friendly'] != 'Yes']
        if len(not_mobile) > 0:
            report.append(f"[!] Ensure mobile-friendly design on {len(not_mobile)} page(s)")
        
        missing_meta = df['Meta Description'].isna()
        if missing_meta.any():
            report.append(f"[!] Add meta descriptions to {missing_meta.sum()} page(s)")
        
        short_meta = df[df['Meta Description'].str.len() < 120]
        if len(short_meta) > 0:
            report.append(f"[!] Expand meta descriptions on {len(short_meta)} page(s) to at least 120 characters")
        
        long_meta = df[df['Meta Description'].str.len() > 160]
        if len(long_meta) > 0:
            report.append(f"[!] Shorten meta descriptions on {len(long_meta)} page(s) to under 160 characters")
        
        duplicate_titles = df['Title'].duplicated().sum()
        if duplicate_titles > 0:
            report.append(f"[!] Fix duplicate titles on {duplicate_titles} page(s)")
        
        duplicate_h1 = df['H1'].duplicated().sum()
        if duplicate_h1 > 0:
            report.append(f"[!] Fix duplicate H1 tags on {duplicate_h1} page(s)")
        
        report.append("")
        report.append("=" * 60)
        
        return "\n".join(report)
    
    except Exception as e:
        return f"Error analyzing data: {str(e)}"

if __name__ == "__main__":
    if os.path.exists(data_path):
        audit_report = analyze_seo_data(data_path)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(audit_report)
        
        pass
    else:
        print(f"Error: Data file not found at {data_path}")
