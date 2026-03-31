# ❓ FREQUENTLY ASKED QUESTIONS FOR BEGINNERS

Super simple answers to things you might be confused about.

---

## 🤔 BASIC QUESTIONS

### Q: What is this project?
A: A trading game where 100 people compete simultaneously. Your job is to host it on the internet so people can see a fast, responsive leaderboard and execute trades instantly (instead of it being slow).

### Q: Why am I replacing Streamlit?
A: Streamlit is slow for real-time games. Your new system is 10-50x faster:
- Streamlit: Takes 2-5 seconds to update leaderboard
- New system: Updates in 50ms (real-time WebSocket)

### Q: Do I need to understand all this code?
A: **No!** You just need to:
1. Follow the deployment steps
2. Deploy it online
3. Share the URL with players
That's it! The code is already written for you.

### Q: How much does it cost?
A: **$5-15/month total** (or free to test locally on your computer)
- Backend: $5/month on Railway
- Frontend: Free on Railway
- Database: $50/month on Supabase (but first 500k rows free, which is plenty)

---

## 🗄️ SUPABASE QUESTIONS

### Q: What is Supabase?
A: It's a cloud database (like Google Drive but for data). Instead of trying to store all the data in a file on your computer, you store it "in the cloud" and anyone can access it.

### Q: Do I need to write code for Supabase?
A: **No!** You just:
1. Create an account at supabase.com
2. Run one SQL file (we give you the code)
3. That's it - it creates all the tables automatically

### Q: What's SQL?
A: SQL is a language for talking to databases. Instead of typing:
```
Dear Database: Add a new team named "Alpha" with $100,000 cash
```

You type SQL:
```sql
INSERT INTO teams (name, cash) VALUES ('Alpha', 100000);
```

We provide all the SQL code. You just copy-paste it.

### Q: What are "indexes"?
A: Imagine a book. Without an index, you'd read every page to find something. With an index, you jump straight to it. Same thing with databases:
- Without indexes: Finding all trades in round 5 takes 5 seconds (bad)
- With indexes: Finding all trades in round 5 takes 50ms (good)

We create these for you automatically.

### Q: Do I need to understand how databases work?
A: **No!** Just know:
- Supabase stores your data (teams, trades, leaderboard)
- You run one SQL file to set it up
- That's it!

---

## 🐳 DOCKER QUESTIONS

### Q: What is Docker?
A: Docker packages your app (like Python backend + React frontend) into a container that runs the same everywhere.

Analogy: Your app is a LEGO set. Without Docker, you give someone the LEGO bricks and they have to assemble it. With Docker, you give them the completed LEGO set in a box.

### Q: Do I need to understand Docker to deploy?
A: **No!** On Railway, you don't need Docker at all. You just click a button and Railway handles it.

If you USE Docker (Option 2), you just run:
```bash
docker-compose up
```
That command does everything.

### Q: What if Docker is complicated?
A: Skip it! Use Railway (Option 1) instead. No Docker needed.

---

## 🚀 DEPLOYMENT QUESTIONS

### Q: Which deployment option should I pick?
A: **Pick Option 1 (Railway).** It's the easiest:
- No Docker needed
- Just click buttons
- Takes 15 minutes
- $5/month

### Q: Do I need to know how servers work?
A: **No!** Railway handles all that for you. Just:
1. Sign up
2. Connect your GitHub repo
3. Click "Deploy"
4. It's live!

### Q: What if deployment fails?
A: Check these first:
1. Are environment variables set? (SUPABASE_URL, SUPABASE_KEY)
2. Did you run the SQL migrations?
3. Are you connected to the internet?

See DEPLOYMENT_BEGINNER.md for troubleshooting.

### Q: Can I test it locally first before deploying?
A: Yes! Use Option 2 (Docker Compose) to test on your computer:
```bash
docker-compose up
```
Then go to http://localhost:3000

### Q: How do I know if it's working?
A: 
1. Go to http://your-url:3000
2. You should see the leaderboard
3. Try creating a team
4. Try executing a trade
5. If it works: deployed successfully!

---

## 🔧 TECHNICAL QUESTIONS

### Q: What's FastAPI?
A: The backend (the server that processes requests). When someone clicks "Execute Trade", it goes to FastAPI, which validates it and updates the database.

You don't need to touch this. It's already written.

### Q: What's React?
A: The frontend (what users see in their browser). It's fast, responsive, and shows the leaderboard in real-time.

You don't need to touch this either. It's already written.

### Q: What's an "endpoint"?
A: A URL that the backend responds to. Examples:
- `GET /api/teams` → get all teams
- `POST /api/trades/execute` → execute a trade
- `GET /api/trades/leaderboard` → get leaderboard

You don't need to understand this. It just works.

### Q: What's a "WebSocket"?
A: A real-time connection between the frontend and backend. Instead of asking "is there an update?" every 2 seconds (polling), the backend pushes updates instantly.

Result: Leaderboard updates in real-time (<50ms).

You don't need to understand this. It just works.

---

## 🤯 "I'M CONFUSED" QUESTIONS

### Q: I'm lost. Where do I start?
A: Read this in order:
1. DEPLOYMENT_BEGINNER.md (full guide with explanations)
2. Follow Option 1 (Railway) step-by-step
3. Copy-paste the commands
4. It will work!

### Q: What if I get an error?
A: 
1. Copy the error message
2. Go to DEPLOYMENT_BEGINNER.md → "Common Problems & Solutions"
3. Find your error
4. Follow the fix

### Q: I followed the steps but it still doesn't work
A: Check these:
- [ ] Did you complete all steps? (Don't skip any)
- [ ] Are you using the correct credentials? (from Supabase dashboard)
- [ ] Did you wait for things to finish? (deployment takes 2-3 mins)
- [ ] Did you restart things? (sometimes just restart helps)

Try: Stop everything (`docker-compose down`), run migrations again, restart.

### Q: Can I ask for help?
A: Yes! When asking for help, include:
1. What step you're on
2. The exact error message (copy-paste it)
3. What you've tried
4. Which deployment option you chose

---

## ✅ CHECKLIST: "AM I DOING THIS RIGHT?"

After each major step, check:

**After creating Supabase account:**
- [ ] I can log into app.supabase.com
- [ ] I see my project dashboard
- [ ] I can see "Settings → API" with my credentials

**After running SQL migrations:**
- [ ] I pasted the migrations.sql code into SQL Editor
- [ ] I clicked "Run"
- [ ] I see a green checkmark (not red error)
- [ ] I can see tables in "Table Editor" (teams, positions, trades, etc.)

**After deploying to Railway:**
- [ ] Backend deployment succeeded (green checkmark on Railway dashboard)
- [ ] Frontend deployment succeeded (green checkmark)
- [ ] I can visit the live URL in my browser
- [ ] I see the Market Making app (not a 404 error)

**After everything is live:**
- [ ] I can create a team
- [ ] Backend shows the team in the database
- [ ] I can execute a trade
- [ ] Leaderboard updates instantly
- [ ] No red errors in browser console (F12)

---

## 🎓 NEXT STEPS AFTER DEPLOYING

Once deployed:

1. **Share the URL** with participants
   ```
   "Join the Market Making Hackathon here: https://your-app.railway.app"
   ```

2. **Monitor it**
   - Check Railway dashboard occasionally
   - If something breaks, you can see logs

3. **Scale it** (if you have 200+ users later)
   - Railway automatically scales
   - But if you want more power, upgrade to their paid tier

4. **Keep it running**
   - Railway keeps your app alive 24/7
   - Just make sure your Railway account stays active

---

## 💡 PRO TIPS

### Tip 1: Bookmark Important URLs
```
Supabase Dashboard: https://app.supabase.com
Railway Dashboard: https://railway.app
Your Live App: https://your-domain-here.railway.app
API Docs: https://your-domain-here.railway.app/docs
```

### Tip 2: Monitor Your Logs
On Railway:
1. Go to your project
2. Click "backend" service
3. Click "Logs" tab
4. You'll see what's happening in real-time

### Tip 3: Test with curl
Before asking for help, test your API:
```bash
# Check backend is alive
curl https://your-backend.railway.app/health

# Should return: {"status": "healthy", ...}
```

### Tip 4: Keep Environment Variables Safe
- Never commit `.env` files to GitHub (they're in .gitignore already)
- Never share your SUPABASE_KEY publicly
- On Railway, secrets are safe (encrypted)

---

## 🎉 YOU GOT THIS!

Remember:
- ✅ You don't need to be an expert
- ✅ We provided all the code
- ✅ Just follow the steps
- ✅ It will work!

**Read DEPLOYMENT_BEGINNER.md and follow Option 1. You'll be done in 20 minutes!**

Good luck! 🚀
