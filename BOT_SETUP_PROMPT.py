#!/usr/bin/env python3
"""
DISCORD BOT PROMPT & AUTOMATION GUIDE

Use this with a discord.py bot to automatically create the entire hackathon
Discord server structure with all categories, channels, roles, and permissions.

Copy the prompt below to give to your bot, or use the automated script section.
"""

# ─────────────────────────────────────────────────────────────────────────────
# 📋 PROMPT FOR YOUR BOT
# ─────────────────────────────────────────────────────────────────────────────

BOT_PROMPT = """
🤖 DISCORD SERVER SETUP AUTOMATION

You are a Discord bot helping to set up the Market-Making AI Hackathon server.
Create the complete server structure as follows:

═══════════════════════════════════════════════════════════════════════════════

1️⃣ CREATE ROLES (in this order)
   • @Organizer — permissions: Administrator
   • @Team Member — permissions: Send Messages, Read Messages
   • @Participant — permissions: Send Messages, Read Messages, React

2️⃣ CREATE CATEGORIES & CHANNELS

─── CORE INFORMATION (Category) ───
   All channels: Read-only for regular members, Organizers can post

   📢 #announcements
      Description: Official hackathon updates and schedule changes
      Pinned Messages:
      • "🎯 MARKET-MAKING AI HACKATHON — MARCH 25TH"
      • "📍 Location: David Sizer Lecture Theatre, QMUL"
    • "🕐 Time: 5:45 PM (sign-ups start)"
      • "✅ MUST be Queen Mary student & have QMML membership"
      • "🔗 Registration: https://qmml-hackathon.streamlit.app"

   📋 #rules-and-code-of-conduct
      Description: Hackathon rules, code of conduct, judging criteria
      Permissions: View-only

   ⏰ #schedule
      Description: Detailed event timeline
      Pinned: 
    • 5:45 PM — Sign-ups start
    • 6:15 PM — Market Making Session
    • 6:45 PM — Market Making Game
    • 8:00 PM — Building begins

   🔗 #resources
      Description: Links to docs, datasets, code templates
      Pinned:
      • Stock data: https://github.com/[your-repo]/hackathon_data/
      • API documentation: [link]
      • Sample strategies: [link]
      • Team setup: https://qmml-hackathon.streamlit.app/

─── COMMUNITY (Category) ───
   All channels: Everyone can post

   💬 #general
      Description: Random chat, networking, team coordination

   🆘 #help-and-support
      Description: Ask organizers questions about rules, technical issues

   🎉 #off-topic
      Description: Memes and general non-hackathon discussion

   🏆 #wins-and-celebrations
      Description: Share successes, milestones, and wins

─── TEAMS (Category) ───
   CREATE 39 CHANNELS (one per team from the registration sheet):

   For EACH team name below, create private channel:
   #🎯-{team-name-lowercase-with-hyphens}

   Teams to create:
   1. 🎯-aa (1 member)
   2. 🎯-agentic-explorers (1 member)
   3. 🎯-alphabetaphi (2 members)
   4. 🎯-aspiring-quants-aq (1 member)
   5. 🎯-buy-high-sell-low (1 member)
   6. 🎯-code (1 member)
   7. 🎯-clankers (1 member)
   8. 🎯-concurrentmodificationexceptions (1 member)
   9. 🎯-dts (1 member)
   10. 🎯-databull (1 member)
   11. 🎯-debug-duo (1 member)
   12. 🎯-finalcommit (1 member)
   13. 🎯-gamma-raiders (1 member)
   14. 🎯-hereforfun (3 members)
   15. 🎯-hotdogtrading (1 member)
   16. 🎯-monte-carlo-collective (1 member)
   17. 🎯-null-pointer-exception (1 member)
   18. 🎯-on-traders (1 member)
   19. 🎯-osbot (1 member)
   20. 🎯-okcomputer (1 member)
   21. 🎯-pnl-pirates (1 member)
   22. 🎯-power-rangers (2 members)
   23. 🎯-qnb (1 member)
   24. 🎯-rayz (1 member)
   25. 🎯-raising-star (1 member)
   26. 🎯-skadoosh (1 member)
   27. 🎯-so (1 member)
   28. 🎯-stochastic-harmony (1 member)
   29. 🎯-team-portia (1 member: Ecem Göksenin Aday - Alina Shah - Arin Kaptan)
   30. 🎯-tech-team (1 member)
   31. 🎯-tensor-trauma (1 member)
   32. 🎯-the-derivatives (3 members)
   33. 🎯-the-innovator (1 member)
   34. 🎯-the-travelling-salesmen (1 member)
   35. 🎯-the-tuff (1 member)
   36. 🎯-twins (1 member)
   37. 🎯-uncs-republic (1 member)
   38. 🎯-unsocial-media (1 member)
   39. 🎯-cicada (1 member)

   For EACH team channel:
   • Description: "Private space for [Team Name] coordination and strategy"
   • Permissions: 
     - Default: @everyone cannot view or post
     - Add specific team members with full access (Send Messages, View Channel)
   • Send welcome message: "Welcome to [Team Name]! 🎯 This is your private space to coordinate strategy and share code. Good luck! 🚀"

─── ORGANIZERS (Category) ───
   Hidden from regular members. Only visible to @Organizer role.

   🔧 #organizers-only
      Description: Organizer coordination and decisions
      Permissions: @Organizer only

   📊 #monitoring
      Description: Technical issues log and alerts
      Permissions: @Organizer only

═══════════════════════════════════════════════════════════════════════════════

3️⃣ PERMISSION MATRIX

Channel             | @Organizer      | @Participant    | @Team Member
────────────────────────────────────────────────────────────────────────
announcements       | Post, Manage    | View Only       | View Only
rules               | Manage          | View Only       | View Only
schedule            | Post, Manage    | View Only       | View Only
resources           | Post, Manage    | View Only       | View Only
general             | Manage          | Post, React     | Post, React
help-and-support    | Manage, Post    | Post, React     | Post, React
off-topic           | Manage          | Post, React     | Post, React
wins-and-celebrates | Manage          | Post, React     | Post, React
🎯-team-channels    | Manage          | Can't see       | Post, React
organizers-only     | Full Access     | Hidden          | Hidden
monitoring          | Full Access     | Hidden          | Hidden

═══════════════════════════════════════════════════════════════════════════════

4️⃣ TEAM MEMBERSHIP (Auto-populate from sheet)

Connect to Google Sheets and for each team channel, add members:

🎯-aa → Anna Kapanadze
🎯-agentic-explorers → Tammy Sisodiya
🎯-alphabetaphi → Kieran Cooke, Mohamed rodani
🎯-aspiring-quants-aq → Khanabil
🎯-buy-high-sell-low → Nimun Bajwa
🎯-code → Subarna Chatterjee
🎯-clankers → Naeemul Islam
🎯-concurrentmodificationexceptions → Zain Kramutally
🎯-dts → Rehaan Khan
🎯-databull → Lisa Chaudhary
🎯-debug-duo → yashaswini talakadu vijaykumar
🎯-finalcommit → George Lazos
🎯-gamma-raiders → Fabian Fulop
🎯-hereforfun → Behlool Khan, Mo k, Amirah Oresanwo
🎯-hotdogtrading → Louis Meyer
🎯-monte-carlo-collective → Jashnoor Singh
🎯-null-pointer-exception → Nishant Kumar
🎯-on-traders → Oscar Alejandro Gallegos Villarreal
🎯-osbot → Sikander Khan, Oscar Gladysz
🎯-okcomputer → Ahmet ADLI
🎯-pnl-pirates → Aniekan Roberts
🎯-power-rangers → Arindita ghosh, Arya Mahesh Dhavale
🎯-qnb → Phi Long Ly
🎯-rayz → Zafir Tawakley
🎯-raising-star → PRAJAPATI HARISHKUMAR KISHORKUMAR
🎯-skadoosh → Jack Bew
🎯-so → Sharmarke Odawaa
🎯-stochastic-harmony → Shivani Burman
🎯-team-portia → Ecem Göksenin Aday, Alina Shah, Arin Kaptan
🎯-tech-team → Shree Ramji
🎯-tensor-trauma → Hafsa Ahmad
🎯-the-derivatives → Srujana K, Sophia Hussain, Jaime Duarte-Niemen
🎯-the-innovator → Chinmayi T S
🎯-the-travelling-salesmen → Eric Kamalendran
🎯-the-tuff → Ekrem Akdemir
🎯-twins → Abdur Raheem Malik
🎯-uncs-republic → Santosh Sullipalayam Rajasekaran
🎯-unsocial-media → Parth Sinha
🎯-cicada → Richard Somovidis

⚠️  24 SOLOS WITHOUT TEAM NAME (need to set team name on website)
    List: [See extracted_teams_no_name.txt for full list]
    Send them to: https://qmml-hackathon.streamlit.app

═══════════════════════════════════════════════════════════════════════════════

5️⃣ FINAL CHECKS

   ✅ All 4 categories created
   ✅ All 32 core channels created (+ 39 team channels = 71 total)
   ✅ All 3 roles created with correct permissions
   ✅ All 39 team channels are private (only team members can view)
   ✅ ORGANIZERS category is hidden from @everyone
   ✅ Core channels are read-only for non-organizers
   ✅ Community channels allow everyone to post
   ✅ All pinned messages added to info channels
   ✅ Team members added to their respective channels

═══════════════════════════════════════════════════════════════════════════════
"""


INITIAL_MESSAGES_PROMPT = '''
You are a Discord bot. Post the following initial messages in the channels listed.
Do not create channels in this step; only send messages.
After each message is posted, react with ✅ to confirm completion.

SERVER: QMUL Market-Making AI Hackathon
DATE: March 25th
TIME: 5:45 PM (sign-ups start)
LOCATION: David Sizer Lecture Theatre, Queen Mary University of London
REGISTRATION/TEAM LINK: https://qmml-hackathon.streamlit.app
QMML MEMBERSHIP LINK: https://www.qmsu.org/groups/qmml/
DISCORD INVITE: https://discord.gg/MTtuQJDX

Post exactly these starter messages:

1) Channel: #announcements
Message:
"""
Welcome to the QMUL Market-Making AI Hackathon.

Event details:
- Date: March 25th
- Time: 5:45 PM (sign-ups start)
- Location: David Sizer Lecture Theatre, Queen Mary University of London

Important requirements:
- You must be a Queen Mary student
- You must have QMML membership: https://www.qmsu.org/groups/qmml/

Set or update your team name here:
https://qmml-hackathon.streamlit.app

Live Discord support and updates are active throughout the event.
"""

2) Channel: #rules-and-code-of-conduct
Message:
"""
Hackathon rules and conduct:

1. Respect everyone. No harassment, discrimination, or disruptive behavior.
2. Fair play only. Do not exploit unauthorized vulnerabilities.
3. Keep work your own team's work unless explicitly allowed.
4. Organizers' decisions on operations and judging are final.
5. Follow venue and university policies at all times.

Judging focus:
- Strategy quality and robustness
- Risk-awareness and market behavior
- Clarity of approach and technical execution

If unsure about a rule, ask in #help-and-support.
"""

3) Channel: #schedule
Message:
"""
Hackathon schedule:

- 5:45 PM: Sign-ups start
- 6:15 PM: Market Making Session
- 6:45 PM: Market Making Game
- 8:00 PM: Building begins

Any live changes will be posted in #announcements.
"""

4) Channel: #resources
Message:
"""
Useful links and resources:

- Team setup / updates: https://qmml-hackathon.streamlit.app
- QMML membership: https://www.qmsu.org/groups/qmml/
- Discord support: https://discord.gg/MTtuQJDX

Data/code references:
- Stock CSV datasets from the hackathon data package
- Your team's private strategy discussion channel under TEAMS

If you need access help, post in #help-and-support.
"""

5) Channel: #general
Message:
"""
Introduce yourself and your team here.

Suggested intro format:
- Name
- Team name
- Experience level (Python/ML/quant)
- What you want to build

Use this channel for hackathon-wide discussion and networking.
"""

6) Channel: #help-and-support
Message:
"""
Need help? Ask here.

Good questions to include:
- What you tried
- Error message/screenshots
- Team name
- Urgency (blocking/non-blocking)

Organizers monitor this channel and will respond as quickly as possible.
"""

7) Channel: #off-topic
Message:
"""
Off-topic chat lives here.

Memes, banter, and non-hackathon discussion are welcome as long as they remain respectful.
"""

8) Channel: #wins-and-celebrations
Message:
"""
Share your milestones here.

Examples:
- First successful run
- Strategy breakthrough
- Big leaderboard jump

Celebrate progress and cheer other teams on.
"""

9) Channel pattern: #🎯-<team-channel>
Message template (post once in every team channel):
"""
Welcome team.

This is your private channel for:
- Strategy discussion
- Coordination and task split
- Sharing code snippets and test notes

Quick checklist:
1. Confirm your final team name
2. Assign roles (data, strategy, execution)
3. Decide a first baseline strategy
4. Track improvements after each round

Good luck and have fun.
"""

10) Channel: #organizers-only
Message:
"""
Organizer control room.

Track here:
- Timeline checkpoints
- Operational issues
- Clarifications issued to participants
- Escalations from #help-and-support
"""

11) Channel: #monitoring
Message:
"""
Monitoring feed.

Use this channel to log:
- Platform incidents
- Access issues
- Major participant blockers
- Resolution timestamps

Format each post as:
[TIME] [SEVERITY] [TEAM/USER] [ISSUE] [OWNER] [STATUS]
"""

Final step:
- After posting all messages, send a summary in #organizers-only with total channels initialized.
'''

# Print the prompt
print(BOT_PROMPT)
print("\n\n" + "=" * 80)
print("INITIAL MESSAGES PROMPT")
print("=" * 80 + "\n")
print(INITIAL_MESSAGES_PROMPT)

# ─────────────────────────────────────────────────────────────────────────────
# 🤖 AUTOMATED SETUP CODE (discord.py)
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n\n" + "="*80)
    print("For automated setup, use the following discord.py code:")
    print("="*80 + "\n")
    
    print("""
import discord
from discord.ext import commands

bot = commands.Bot(command_prefix="!")

@bot.command()
@commands.is_owner()
async def setup_hackathon_server(ctx):
    '''Create complete hackathon Discord server structure'''
    
    guild = ctx.guild
    
    # 1. Create roles
    organizer_role = await guild.create_role(
        name="Organizer",
        permissions=discord.Permissions(administrator=True),
        color=discord.Color.red()
    )
    
    team_member_role = await guild.create_role(
        name="Team Member",
        permissions=discord.Permissions(
            send_messages=True,
            read_messages=True,
            read_message_history=True
        ),
        color=discord.Color.blue()
    )
    
    participant_role = await guild.create_role(
        name="Participant",
        permissions=discord.Permissions(
            send_messages=True,
            read_messages=True,
            read_message_history=True,
            add_reactions=True
        ),
        color=discord.Color.green()
    )
    
    # 2. Create categories and channels
    
    # CORE INFORMATION
    core_category = await guild.create_category("CORE INFORMATION")
    
    announcements = await guild.create_text_channel(
        "announcements",
        category=core_category,
        topic="Official hackathon updates, schedule changes, results"
    )
    
    rules = await guild.create_text_channel(
        "rules-and-code-of-conduct",
        category=core_category,
        topic="Hackathon rules, code of conduct, judging criteria"
    )
    
    schedule = await guild.create_text_channel(
        "schedule",
        category=core_category,
        topic="Detailed event timeline"
    )
    
    resources = await guild.create_text_channel(
        "resources",
        category=core_category,
        topic="Links to documentation, datasets, code templates"
    )
    
    # COMMUNITY
    community_category = await guild.create_category("COMMUNITY")
    
    general = await guild.create_text_channel(
        "general",
        category=community_category
    )
    
    help_support = await guild.create_text_channel(
        "help-and-support",
        category=community_category
    )
    
    off_topic = await guild.create_text_channel(
        "off-topic",
        category=community_category
    )
    
    wins = await guild.create_text_channel(
        "wins-and-celebrations",
        category=community_category
    )
    
    # TEAMS
    teams_category = await guild.create_category("TEAMS")
    
    # Add these team channel names (from extracted teams):
    team_names = [
        "🎯-aa", "🎯-agentic-explorers", "🎯-alphabetaphi",
        "🎯-aspiring-quants-aq", "🎯-buy-high-sell-low", "🎯-code",
        "🎯-clankers", "🎯-concurrentmodificationexceptions", "🎯-dts",
        "🎯-databull", "🎯-debug-duo", "🎯-finalcommit",
        "🎯-gamma-raiders", "🎯-hereforfun", "🎯-hotdogtrading",
        "🎯-monte-carlo-collective", "🎯-null-pointer-exception", "🎯-on-traders",
        "🎯-osbot", "🎯-okcomputer", "🎯-pnl-pirates",
        "🎯-power-rangers", "🎯-qnb", "🎯-rayz",
        "🎯-raising-star", "🎯-skadoosh", "🎯-so",
        "🎯-stochastic-harmony", "🎯-team-portia", "🎯-tech-team",
        "🎯-tensor-trauma", "🎯-the-derivatives", "🎯-the-innovator",
        "🎯-the-travelling-salesmen", "🎯-the-tuff", "🎯-twins",
        "🎯-uncs-republic", "🎯-unsocial-media", "🎯-cicada"
    ]
    
    for team_name in team_names:
        # Create private channel (not visible to @everyone)
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            team_member_role: discord.PermissionOverwrite(view_channel=True)
        }
        
        await guild.create_text_channel(
            team_name,
            category=teams_category,
            overwrites=overwrites
        )
    
    # ORGANIZERS
    organizer_category = await guild.create_category(
        "ORGANIZERS",
        overwrites={guild.default_role: discord.PermissionOverwrite(view_channel=False)}
    )
    
    organizers_only = await guild.create_text_channel(
        "organizers-only",
        category=organizer_category
    )
    
    monitoring = await guild.create_text_channel(
        "monitoring",
        category=organizer_category
    )
    
    await ctx.send("✅ Server setup complete!")
    
# Run the bot
bot.run("YOUR_BOT_TOKEN")
    """)
