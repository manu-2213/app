"""
Alternative: Deduplicate from exported CSV file
Use this if you want to work with an exported Excel/CSV instead of Google Sheets directly
"""

import csv
from pathlib import Path
from datetime import datetime


def deduplicate_csv(input_file, output_file=None):
    """
    Deduplicates a CSV file exported from the Google Sheet.
    
    Expected columns: timestamp, name, email, university, degree, team_name, ...
    
    Preserves:
      1. Entries with team_name first
      2. Latest submissions (by timestamp) if no team_name
    """
    
    if not Path(input_file).exists():
        print(f"❌ Error: {input_file} not found")
        return
    
    # Read the CSV
    rows = []
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    if not rows:
        print("❌ No data found in CSV")
        return
    
    print(f"✅ Loaded {len(rows)} rows from {input_file}\n")
    
    # Group by email
    email_groups = {}
    for i, row in enumerate(rows):
        email = row.get('email', '').strip().lower()
        if email:
            if email not in email_groups:
                email_groups[email] = []
            email_groups[email].append((i, row))
    
    # Identify duplicates and rows to keep
    rows_to_keep = set()
    rows_to_delete = []
    
    for email, entries in email_groups.items():
        if len(entries) <= 1:
            rows_to_keep.add(entries[0][0])
            continue  # No duplicates
        
        print(f"--- Email: {email} ({len(entries)} entries) ---")
        
        # Separate entries with and without team names
        with_team = []
        without_team = []
        
        for idx, row in entries:
            team_name = row.get('team_name', '').strip()
            if team_name:
                with_team.append((idx, row, team_name))
            else:
                without_team.append((idx, row))
        
        if with_team:
            # Keep the one with team name, delete the rest
            keep_idx = with_team[0][0]
            rows_to_keep.add(keep_idx)
            print(f"✓ Keeping row {keep_idx + 2}: team_name='{with_team[0][2]}'")  # +2 for header
            
            for idx, _, _ in with_team[1:]:
                rows_to_delete.append(idx)
                print(f"✗ Marking row {idx + 2} for deletion: duplicate with team_name")
            
            for idx, _ in without_team:
                rows_to_delete.append(idx)
                print(f"✗ Marking row {idx + 2} for deletion: duplicate without team_name")
        else:
            # No team names, keep the latest (max timestamp)
            latest_idx, latest_row = max(without_team, key=lambda x: x[1].get('timestamp', ''))
            rows_to_keep.add(latest_idx)
            timestamp_str = latest_row.get('timestamp', 'unknown')
            print(f"✓ Keeping row {latest_idx + 2}: timestamp='{timestamp_str[:19]}'")
            
            for idx, _ in without_team:
                if idx != latest_idx:
                    rows_to_delete.append(idx)
                    print(f"✗ Marking row {idx + 2} for deletion: older duplicate")
        
        print()
    
    # Write output
    if rows_to_delete:
        if output_file is None:
            output_file = input_file.replace('.csv', '_deduplicated.csv')
        
        deduplicated_rows = [rows[i] for i in sorted(rows_to_keep)]
        
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            if rows:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(deduplicated_rows)
        
        print(f"\n{'='*60}")
        print(f"✅ Removed {len(rows_to_delete)} duplicate rows")
        print(f"✅ Kept {len(deduplicated_rows)} unique registrations")
        print(f"✅ Saved to: {output_file}")
        print(f"{'='*60}")
    else:
        print("\n✅ No duplicates found!")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("\nUsage: python deduplicate_csv.py <input_file.csv> [output_file.csv]")
        print("\nExample:")
        print("  python deduplicate_csv.py participants.csv participants_clean.csv")
        print("\nIf output file is not specified, creates '<input>_deduplicated.csv'")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    print("\n" + "="*60)
    print("  Participant Deduplication (CSV Mode)")
    print("="*60 + "\n")
    
    deduplicate_csv(input_file, output_file)
