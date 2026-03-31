# How to Deduplicate Participant Registrations

## What it does
Removes duplicate entries by email, following these rules:
1. **Preserves entries with team names first** — If an email has multiple entries, keep the ones with `team_name` filled
2. **Keeps latest submissions** — If no entries have team names, keep the most recent submission (by timestamp)

## Two Options

### Option 1: Direct Google Sheets Deduplication (Recommended)
Directly modifies the Google Sheet without exporting.

#### Setup
```bash
cd /Users/manu13/Desktop/PHD/Hackathons/MarketMaking
pip install toml  # or python 3.11+ has built-in tomllib
```

#### Run
```bash
python deduplicate_participants.py
```

This script will:
- Load credentials from `.streamlit/secrets.toml`
- Connect to Google Sheets
- Identify and display duplicates
- **Delete** duplicate rows directly from the sheet
- Confirm changes with statistics

---

### Option 2: CSV File Deduplication
Export the Google Sheet to CSV, deduplicate locally, then reimport if needed.

#### Prepare the CSV
1. In Google Sheets, go to **File → Download → Comma Separated Values (.csv)**
2. Save as `participants.csv`

#### Run
```bash
python deduplicate_csv.py participants.csv
```

Or specify an output file:
```bash
python deduplicate_csv.py participants.csv participants_clean.csv
```

This script will:
- Read the CSV file
- Identify duplicates
- Create a new CSV with duplicates removed
- Show you the results **without modifying the original**
- You can then review and upload back to Google Sheets if satisfied

---

## Example Output

```
=============================================================
  Participant Deduplication
=============================================================

✅ Loaded 47 rows from participants.csv

--- Email: john@example.com (3 entries) ---
✓ Keeping row 5: team_name='Team Alpha'
✗ Marking row 12 for deletion: duplicate with team_name
✗ Marking row 23 for deletion: duplicate without team_name

--- Email: jane@example.com (2 entries) ---
✓ Keeping row 15: timestamp='2025-03-24T10:30'
✗ Marking row 8 for deletion: older duplicate

==========================================================
✅ Removed 3 duplicate rows
✅ Kept 44 unique registrations
✅ Saved to: participants_clean.csv
==========================================================
```

---

## Choosing Between Options

| Factor | Google Sheets | CSV |
|--------|--------------|-----|
| **Speed** | Faster | Slightly slower |
| **Reversibility** | Direct changes | Can review first |
| **Manual Review** | No | Yes |
| **Requirements** | toml package | None (optional) |
| **Risk** | Modifies original | Safe, creates new file |

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'toml'"
For Option 1, install toml:
```bash
pip install toml
```
Or use Python 3.11+ which has built-in `tomllib`

### "Could not connect to Google Sheets"
- Verify `.streamlit/secrets.toml` exists and has valid credentials
- Check that the service account email is shared with the spreadsheet
- Ensure the `spreadsheet_id` matches

### CSV file not found
- Make sure the CSV is in the MarketMaking directory, or provide the full path:
```bash
python deduplicate_csv.py /path/to/participants.csv
```



