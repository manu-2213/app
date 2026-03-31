"""
Deduplicates participant registrations in Google Sheets by email.
Preserves:
  1. Entries with team names first
  2. Latest submissions (by timestamp) if no team name
"""

from pathlib import Path
from datetime import datetime

try:
    import tomllib  # Python 3.11+
except ImportError:
    import toml as tomllib  # Fallback

try:
    import gspread
    from google.oauth2.service_account import Credentials
    GOOGLE_AVAILABLE = True
except ImportError:
    GOOGLE_AVAILABLE = False


def load_secrets_toml(toml_path):
    """Load secrets from TOML file."""
    try:
        with open(toml_path, 'rb') as f:
            return tomllib.load(f)
    except Exception as e:
        print(f"❌ Error loading secrets: {e}")
        return None


def get_gsheet():
    """Return the worksheet from the configured Google Sheet."""
    
    if not GOOGLE_AVAILABLE:
        print("❌ Error: Google Sheets libraries not available")
        print("   Install with: pip install gspread google-auth")
        return None
    
    # Use hardcoded path instead of __file__ for better compatibility
    home = Path.home()
    landing_dir = home / "Desktop/PHD/Hackathons/MarketMaking/landing website"
    secrets_file = landing_dir / ".streamlit" / "secrets.toml"
    
    if not secrets_file.exists():
        print(f"❌ Error: {secrets_file} not found")
        return None
    
    secrets = load_secrets_toml(str(secrets_file))
    if secrets is None:
        return None
    
    try:
        creds_info = secrets.get("gcp_service_account", {})
        sheet_id = secrets.get("sheets", {}).get("spreadsheet_id", "")
        
        if not sheet_id:
            print("❌ Error: spreadsheet_id not found in secrets.toml")
            return None
        if not creds_info or "type" not in creds_info:
            print("❌ Error: gcp_service_account not properly configured in secrets.toml")
            return None
            
    except Exception as e:
        print(f"❌ Error parsing secrets: {e}")
        return None
    
    _SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    
    try:
        print("Connecting to Google Sheets...")
        creds = Credentials.from_service_account_info(creds_info, scopes=_SCOPES)
        gc = gspread.authorize(creds)
        sh = gc.open_by_key(sheet_id)
        return sh.sheet1
    except Exception as e:
        print(f"❌ Error connecting to Google Sheets: {e}")
        print("\nMake sure:")
        print("  1. The service account has access to the spreadsheet")
        print("  2. The spreadsheet_id is correct")
        print("  3. All credentials are properly filled in secrets.toml")
        return None


def deduplicate_registrations(ws):
    """
    Deduplicates registrations by email.
    Preserves:
      1. Entries with non-empty team_name first
      2. Latest submission (by timestamp) if no team name
    """
    rows = ws.get_all_values()
    
    if len(rows) <= 1:
        print("No data to deduplicate")
        return
    
    header = rows[0]
    data_rows = rows[1:]
    
    # Find column indices
    email_idx = header.index("email")
    team_name_idx = header.index("team_name")
    timestamp_idx = header.index("timestamp")
    
    # Group by email
    email_groups = {}
    for i, row in enumerate(data_rows):
        if len(row) > email_idx:
            email = row[email_idx].strip().lower()
            if email:
                if email not in email_groups:
                    email_groups[email] = []
                email_groups[email].append((i + 2, row))  # +2 because header is row 1
    
    # Find rows to delete (keep the best one, delete the rest)
    rows_to_delete = []
    
    for email, entries in email_groups.items():
        if len(entries) <= 1:
            continue  # No duplicates
        
        print(f"\n--- Email: {email} ({len(entries)} entries) ---")
        
        # Separate entries with and without team names
        with_team = []
        without_team = []
        
        for row_num, row in entries:
            team_name = row[team_name_idx].strip() if len(row) > team_name_idx else ""
            if team_name:
                with_team.append((row_num, row, team_name))
            else:
                without_team.append((row_num, row))
        
        if with_team:
            # Keep the one with team name, delete the rest
            keep_row_num = with_team[0][0]
            print(f"✓ Keeping row {keep_row_num}: team_name='{with_team[0][2]}'")
            
            for row_num, _, _ in with_team[1:]:
                print(f"✗ Deleting row {row_num}: duplicate with team_name")
                rows_to_delete.append(row_num)
            
            for row_num, _ in without_team:
                print(f"✗ Deleting row {row_num}: duplicate without team_name")
                rows_to_delete.append(row_num)
        else:
            # No team names, keep the latest (max timestamp)
            latest_row_num, latest_row = max(without_team, key=lambda x: x[1][timestamp_idx])
            timestamp_str = latest_row[timestamp_idx]
            print(f"✓ Keeping row {latest_row_num}: timestamp='{timestamp_str}'")
            
            for row_num, _ in without_team:
                if row_num != latest_row_num:
                    print(f"✗ Deleting row {row_num}: older duplicate")
                    rows_to_delete.append(row_num)
    
    # Sort in descending order to avoid index shifting issues
    rows_to_delete.sort(reverse=True)
    
    if rows_to_delete:
        print(f"\n\n{'='*50}")
        print(f"Total rows to delete: {len(rows_to_delete)}")
        print(f"Rows: {sorted(rows_to_delete)}")
        print(f"{'='*50}")
        
        # Delete rows from the sheet (Google Sheets API uses 1-based indexing)
        for row_num in rows_to_delete:
            print(f"Deleting row {row_num}...")
            ws.delete_rows(row_num)
            
        print(f"\n✓ Successfully deleted {len(rows_to_delete)} duplicate rows!")
    else:
        print("\n✓ No duplicates found!")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("  Market-Making Hackathon — Participant Deduplication")
    print("="*70 + "\n")
    
    ws = get_gsheet()
    if ws:
        print("✅ Connected to Google Sheets\n")
        deduplicate_registrations(ws)
        print("\n✅ Deduplication complete!")
    else:
        print("\n❌ Could not connect to Google Sheets")
        print("\nTo fix this, ensure:")
        print("  • landing website/.streamlit/secrets.toml exists")
        print("  • The toml package is installed: pip install toml")
        print("  • All GCP credentials are filled in secrets.toml")
        print("  • The service account email is shared with the spreadsheet")


