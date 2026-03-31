# 🎮 QMUL Market-Making AI Hackathon — Discord Server Setup Guide

## 📋 Server Structure Overview

This guide provides the complete Discord organization for the hackathon, including:
- **Core Infrastructure**: Announcements, rules, schedules
- **Community Spaces**: General chat, help/support, off-topic
- **Resources**: Documentation, templates, datasets
- **Team Channels**: One private channel per registered team
- **Administration**: Organizer-only channels

---

## 🏗️ CHANNEL STRUCTURE

### 1. **CORE INFORMATION** (Category)
Locked channels (view-only for most members)

#### `📢 announcements`
- **Description**: Official hackathon updates, schedule changes, winners announcement
- **Permissions**: Only organizers can post, everyone can view
- **Pinned messages**:
  - Event details: March 25th, 6pm, David Sizer Lecture Theatre
  - Arrival time: 15 minutes early (limited seats)
  - QMML membership requirement
  - Discord invite link

#### `📋 rules-and-code-of-conduct`
- **Description**: Hackathon rules, code of conduct, judging criteria
- **Permissions**: Read-only

#### `⏰ schedule`
- **Description**: Detailed timeline for the hackathon
- **Pinned**: 
  - 6:00 PM: Doors open
  - 6:15 PM: Opening ceremony & keynote
  - 6:30 PM: Market-making explanation & trading rules
  - 7:00 PM: Coding begins
  - 7:30 PM: First game round starts
  - etc.

#### `🔗 resources`
- **Description**: Links to documentation, sample code, datasets
- **Pinned**:
  - Link to Google Sheets with stock data
  - API documentation
  - Sample trading strategies
  - Link to frontend registration: https://qmml-hackathon.streamlit.app

---

### 2. **COMMUNITY** (Category)

#### `💬 general`
- **Description**: Random chat, networking, team coordination
- **Permissions**: Everyone can post

#### `🆘 help-and-support`
- **Description**: Ask organizers questions about rules, technical issues, environment setup
- **Permissions**: Everyone can post, organizers monitor and respond

#### `🎉 off-topic`
- **Description**: Memes, general chat not related to hackathon
- **Permissions**: Everyone can post

#### `🏆 wins-and-celebrations`
- **Description**: Share successes, milestones, funny moments
- **Permissions**: Everyone can post

---

### 3. **TEAMS** (Category)
**One channel per team with team name**

#### `#🎯-team-name-1`
- **Description**: Private space for Team Name 1 coordination and strategy
- **Permissions**: 
  - Only team members can view/post
  - Team members: [Auto-populate with registered team members]
- **Members**: Pull from spreadsheet team_name + team_members

#### `#🎯-team-name-2`
- **Description**: Private space for Team Name 2 coordination and strategy
- **Permissions**: Only team members can view/post
- **Members**: [Auto-populate from spreadsheet]

[Repeat for all registered teams with team_name set]

---

### 4. **ORGANIZERS** (Category)
Only visible to organizers

#### `🔧 organizers-only`
- **Description**: Organizer coordination, troubleshooting, decisions
- **Permissions**: Organizers only

#### `📊 monitoring`
- **Description**: Log of submissions, technical issues, automated alerts
- **Permissions**: Organizers only

---

## 🤖 AUTOMATED TEAM CHANNEL GENERATION

### Python Script to Create Channels (Example)

```python
import gspread
from google.oauth2.service_account import Credentials
import tomllib
from pathlib import Path

# Load secrets
with open(".streamlit/secrets.toml", "rb") as f:
    secrets = tomllib.load(f)

# Connect to Google Sheets
creds = Credentials.from_service_account_info(
    secrets["gcp_service_account"],
    scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"]
)
gc = gspread.authorize(creds)
ws = gc.open_by_key(secrets["sheets"]["spreadsheet_id"]).sheet1

# Extract unique team names
rows = ws.get_all_values()
header = rows[0]
team_name_idx = header.index("team_name")

unique_teams = set()
for r in rows[1:]:
    if len(r) > team_name_idx:
        team_name = (r[team_name_idx] or "").strip()
        if team_name:
            unique_teams.add(team_name)

print("Unique teams found:")
for team in sorted(unique_teams):
    print(f"  - {team}")
    # Use Discord.py or discord.py API to create channel
    # channel_name = f"🎯-{team.lower().replace(' ', '-')}"
```

---

## 📝 TEAM CHANNEL NAMING CONVENTION

For each team with a `team_name` in the spreadsheet:
- **Format**: `🎯-{team-name-lowercase-with-hyphens}`
- **Examples**:
  - Team "Alpha Traders" → `#🎯-alpha-traders`
  - Team "QuantMasters" → `#🎯-quantmasters`
  - Team "ML Wizards" → `#🎯-ml-wizards`

---

## 👥 TEAM CHANNEL MEMBERSHIP

### Automatic Population
For each team channel, add members based on the registration sheet:
1. Filter registrants where `team_name` matches the channel
2. Add all members from that team
3. Set role: @Team Member (custom role) or use discord role for team

### Manual Fallback
If using Discord.py bot:
```python
# Get team members from sheet
team_members = [p for p in registrants if p["team_name"] == "AlphaTeam"]

# Add to Discord channel
for member in team_members:
    # discord_user = find_user_by_email(member["email"])
    # await channel.add_members(discord_user)
```

---

## 🚀 SETUP CHECKLIST

### Phase 1: Core Structure
- [ ] Create "CORE INFORMATION" category
- [ ] Create `📢 announcements` channel
- [ ] Create `📋 rules-and-code-of-conduct` channel
- [ ] Create `⏰ schedule` channel
- [ ] Create `🔗 resources` channel
- [ ] Pin all required messages

### Phase 2: Community
- [ ] Create "COMMUNITY" category
- [ ] Create `💬 general`, `🆘 help-and-support`, `🎉 off-topic`, `🏆 wins-and-celebrations`

### Phase 3: Teams
- [ ] Create "TEAMS" category
- [ ] Extract all unique `team_name` values from spreadsheet
- [ ] Create one channel per team: `#🎯-{team-name}`
- [ ] Set channels to private (only team members can view)
- [ ] Add team members to their respective channels

### Phase 4: Organizers
- [ ] Create "ORGANIZERS" category (hidden from members)
- [ ] Create `🔧 organizers-only` and `📊 monitoring` channels

### Phase 5: Roles & Permissions
- [ ] Create Role: @Organizer (admin permissions)
- [ ] Create Role: @Team Member (can post in team channels)
- [ ] Create Role: @Participant (can post in general channels)
- [ ] Set up permission overrides per channel

---

## 🔐 PERMISSION MATRIX

| Channel | Organizers | Participants | Specific Team |
|---------|-----------|--------------|--------------|
| announcements | Post, Manage | View Only | View Only |
| rules | Post, Manage | View Only | View Only |
| schedule | Post, Manage | View Only | View Only |
| resources | Post, Manage | View Only | View Only |
| general | Manage | Post, React | Post, React |
| help-and-support | Manage, Post | Post, React | Post, React |
| off-topic | Manage | Post, React | Post, React |
| Team Channel | Manage | Can't see | **Post, React** |
| organizers-only | Full Access | Can't see | Can't see |

---

## 📊 TEAMS FROM CURRENT REGISTRATION (Placeholder)

Based on the current registration sheet, unique teams include:
```
Team channels to create:
- (Run extraction script to populate this list)
- Each team_name from "team_name" column becomes a channel:
  - 🎯-team-name-1
  - 🎯-team-name-2
  - 🎯-team-name-3
  - ... etc
```

**To get the actual list**, run the Python script above to extract all unique team_names from your Google Sheet.

---

## 🤸 QUICK SETUP (Discord)

### Manual Setup Steps:
1. Create server categories in this order:
   - CORE INFORMATION
   - COMMUNITY
   - TEAMS
   - ORGANIZERS

2. Create channels under each category (see structure above)

3. Set category permissions:
   - Everyone can see CORE INFO and COMMUNITY
   - Teams category: Private channels per team
   - ORGANIZERS: Hidden from regular members

4. For team channels:
   - Extract all unique team_name values
   - Create a channel for each
   - Add team members (manual or via bot)

5. Set up roles:
   - @Organizer (admin)
   - @Team Member
   - @Participant

---

## ⚙️ AUTOMATION OPTION

For full automation, use a Discord bot with `discord.py`:

```python
import discord
from discord.ext import commands

# Bot setup (pseudo-code)
bot = commands.Bot(command_prefix="!")

@bot.command()
async def setup_teams(ctx):
    """Create all team channels from spreadsheet"""
    # Get teams from Google Sheets
    teams = get_unique_teams_from_sheet()
    
    # Create category if doesn't exist
    teams_category = await find_or_create_category("TEAMS")
    
    # Create channel per team
    for team_name in teams:
        channel_name = f"🎯-{team_name.lower().replace(' ', '-')}"
        
        # Create private channel
        overwrites = {
            ctx.guild.default_role: discord.PermissionOverwrite(view_channel=False),
            ctx.author: discord.PermissionOverwrite(view_channel=True)
        }
        
        channel = await teams_category.create_text_channel(
            channel_name,
            overwrites=overwrites
        )
        
        # Add team members
        team_members = get_team_members_from_sheet(team_name)
        for member_email in team_members:
            discord_user = find_discord_user_by_email(member_email)
            if discord_user:
                # Add user to channel
                pass
```

---

## 📌 KEY INFORMATION TO PIN IN EACH CHANNEL

### #announcements
```
🎯 MARKET-MAKING AI HACKATHON — MARCH 25TH
📍 Location: David Sizer Lecture Theatre, Queen Mary University of London
🕐 Time: 6:00 PM (arrive 15 minutes early)
✅ MUST be a Queen Mary student
✅ MUST have QMML membership: https://www.qmsu.org/groups/qmml/

🔗 Registration/Team Setup: https://qmml-hackathon.streamlit.app

Questions? Ask in #help-and-support
```

### #resources
```
📊 Stock Data: [Link to hackathon_data folder]
📖 API Docs: [Link to documentation]
💻 Sample Code: [Link to templates/examples]
🎓 Strategy Guide: [Link to best practices]

All files available in the shared drive/repo.
```

### Team Channels
```
Welcome to [Team Name]! 🎯
This is your private space to coordinate strategy, share code, and celebrate wins.
Good luck! 🚀
```

---

## 🎊 POST-HACKATHON

- Move all team channels to archive after hackathon ends
- Announce winners in #announcements with celebration reactions
- Create #results channel with rankings/stats
- Keep #organizers-only for post-mortem cleanup

---

**Questions or suggestions for the Discord setup? Let me know!** 🚀
