# ✅ VERIFICATION CHECKLIST - Market Making Deployment

Print this out and check off each item as you complete it!

---

## 🔷 BEFORE YOU START

- [ ] Created Supabase account (supabase.com)
- [ ] Created Railway account (railway.app) - if using Option 1
- [ ] Have Supabase project credentials saved somewhere (URL + API Key)
- [ ] Can access this GitHub repo / have code files
- [ ] Have 30 minutes free time

---

## 🔷 DATABASE SETUP (all options)

- [ ] Supabase project created and named (e.g., "marketmaking-db")
- [ ] Found "Project URL" in Supabase Settings → API
- [ ] Found "API Key" (anon key) in Supabase Settings → API
- [ ] Opened SQL Editor in Supabase dashboard
- [ ] Copied migrations.sql content from this repo
- [ ] Pasted into SQL Editor
- [ ] Clicked "Run" button
- [ ] Got green checkmark (not red error)
- [ ] Verified tables exist:
  - [ ] game_state table visible in "Table Editor"
  - [ ] teams table visible
  - [ ] positions table visible
  - [ ] trades table visible
  - [ ] spreads table visible

---

## 🔷 OPTION 1: RAILWAY DEPLOYMENT

**✅ Skip this section if using Option 2 or 3 locally**

### Supabase Credentials Setup (Copy-paste into Railway)
- [ ] Have Supabase Project URL (looks like: https://xxx.supabase.co)
- [ ] Have Supabase API Key (long string starting with eyJ)
- [ ] Have admin password ready (or use default: admin123, then change later)

### Railway Backend Deployment
- [ ] Created Railway account
- [ ] Connected to GitHub
- [ ] Created new project
- [ ] Selected "backend" folder
- [ ] Set environment variables in Railway dashboard:
  - [ ] SUPABASE_URL = your Supabase Project URL
  - [ ] SUPABASE_KEY = your Supabase API Key
  - [ ] ADMIN_PASSWORD = your chosen password
- [ ] Clicked "Deploy"
- [ ] Waited for deployment (2-3 minutes, shows green checkmark)
- [ ] Copied backend URL from Railway dashboard (looks like: https://xxx.railway.app)
- [ ] Tested backend health:
  ```bash
  curl https://your-backend-url.railway.app/health
  ```
  Expected: `{"status":"healthy"}`
  - [ ] Got success response (not 404 or connection error)

### Railway Frontend Deployment
- [ ] In Railway dashboard, added new service for "frontend" folder
- [ ] Set environment variables in Railway dashboard:
  - [ ] VITE_API_URL = your backend URL (e.g., https://xxx.railway.app)
- [ ] Clicked "Deploy"
- [ ] Waited for deployment (2-3 minutes)
- [ ] Copied frontend URL from Railway dashboard (looks like: https://yyy.railway.app)

### Testing Live Deployment
- [ ] Opened frontend URL in browser
- [ ] App loaded (should see Market Making header, not 404 error)
- [ ] Checked browser console (F12) for red errors
  - [ ] No CORS errors
  - [ ] No WebSocket connection errors
- [ ] Created a test team
- [ ] Verified team appeared in leaderboard
- [ ] Executed a test trade
- [ ] Verified trade executed (no error modal)
- [ ] Checked leaderboard updated
- [ ] Closed browser console (all tests done)

---

## 🔷 OPTION 2: LOCAL DOCKER DEPLOYMENT

**✅ Skip this section if using Option 1 or just testing locally**

### Docker Setup
- [ ] Installed Docker Desktop (docker.com)
- [ ] Started Docker Desktop (should see Docker icon in menu bar)
- [ ] Verified Docker installed:
  ```bash
  docker --version
  ```
  Expected: Docker version xx.xx.x
  - [ ] Got version output (not "command not found")

### Environment File Setup
- [ ] Created `.env` file in project root:
  ```bash
  SUPABASE_URL=https://your-project.supabase.co
  SUPABASE_KEY=your-api-key
  ADMIN_PASSWORD=admin123
  ```
- [ ] Saved `.env` file (should appear in file list)
- [ ] Verified `.env` is NOT in GitHub (check .gitignore, should have `.env`)

### Building & Running Docker
- [ ] Opened terminal in project root directory
- [ ] Ran command:
  ```bash
  docker-compose build
  ```
  Expected: Shows building backend and frontend containers
  - [ ] Completed without errors (should say "Successfully tagged")

- [ ] Ran command:
  ```bash
  docker-compose up
  ```
  Expected: Both services start (backend on port 8000, frontend on port 3000)
  - [ ] Backend running (should see "Uvicorn running on 0.0.0.0:8000")
  - [ ] Frontend running (should see "VITE v..." or similar)
  - [ ] No red error messages

### Testing Local Deployment
- [ ] Opened browser to http://localhost:3000
- [ ] App loaded (should see Market Making header, not connection error)
- [ ] Checked browser console (F12) for errors
  - [ ] No CORS errors (none expected, since local)
  - [ ] No 404 errors
- [ ] Created test team
- [ ] Executed test trade
- [ ] Verified leaderboard updated
- [ ] Stopped docker-compose (Ctrl+C in terminal)
- [ ] Verified app no longer accessible (should show connection refused)

---

## 🔷 OPTION 3: MANUAL SETUP (LOCAL)

**✅ Skip this section if using Option 1 or 2**

### Python Backend Setup
- [ ] Opened new terminal window 1
- [ ] Navigated to `backend/` folder:
  ```bash
  cd backend
  ```
- [ ] Created Python virtual environment:
  ```bash
  python -m venv venv
  ```
  Expected: `venv` folder created
  - [ ] Folder exists

- [ ] Activated virtual environment:
  ```bash
  source venv/bin/activate  # Mac/Linux
  # OR
  venv\Scripts\activate  # Windows
  ```
  Expected: Terminal shows `(venv)` prefix
  - [ ] Sees `(venv)` in terminal

- [ ] Installed dependencies:
  ```bash
  pip install -r requirements.txt
  ```
  Expected: Many packages install (takes 1-2 min)
  - [ ] Completed without errors

- [ ] Created `.env` file in backend folder:
  ```
  SUPABASE_URL=https://your-project.supabase.co
  SUPABASE_KEY=your-api-key
  ADMIN_PASSWORD=admin123
  ```
- [ ] Saved `.env` file

- [ ] Started backend:
  ```bash
  uvicorn main:app --reload
  ```
  Expected: Shows "Uvicorn running on http://127.0.0.1:8000"
  - [ ] Server started successfully
  - [ ] Sees "Application startup complete"

### React Frontend Setup (NEW TERMINAL WINDOW)
- [ ] Opened new terminal window 2 (keep window 1 running)
- [ ] Navigated to `frontend/` folder:
  ```bash
  cd frontend
  ```
- [ ] Installed dependencies:
  ```bash
  npm install
  ```
  Expected: Many packages install (takes 2-3 min)
  - [ ] Completed without errors

- [ ] Created `.env.local` file in frontend folder:
  ```
  VITE_API_URL=http://localhost:8000
  ```
- [ ] Saved `.env.local` file

- [ ] Started frontend:
  ```bash
  npm run dev
  ```
  Expected: Shows "VITE v..." and "Local: http://localhost:5173"
  - [ ] Server started successfully
  - [ ] Sees "ready in xx ms"

### Testing Manual Setup
- [ ] Opened browser to http://localhost:5173 (or http://localhost:3000)
- [ ] App loaded
- [ ] Created test team
- [ ] Executed test trade
- [ ] Verified leaderboard updated in real-time

---

## 🔷 FINAL VERIFICATION (ALL OPTIONS)

### API is Working?
```bash
curl https://your-app-url/health
```
Expected: `{"status":"healthy",...}`
- [ ] Works

### Database Connected?
```bash
curl https://your-app-url/api/teams
```
Expected: JSON response, possibly empty `[]` or list of teams
- [ ] Works (no 500 error)

### Frontend Loads?
Open in browser: https://your-app-url/
- [ ] Loads (not 404)
- [ ] Shows Market Making header
- [ ] Shows leaderboard section

### WebSocket Connected?
- [ ] Open DevTools (F12)
- [ ] Go to Console tab
- [ ] Refresh page
- [ ] Should see NO red error messages about WebSocket
- [ ] Try executing a trade
- [ ] Leaderboard should update instantly (not after 2-5 seconds)

---

## 🔷 FINAL SUCCESS CRITERIA

You're done when:
- [ ] App is live at a URL
- [ ] 100+ people can access it simultaneously
- [ ] Trades execute in <500ms (no spinning wheel for 5 seconds)
- [ ] Leaderboard updates in real-time
- [ ] No red errors in browser console
- [ ] No database errors in backend logs

**Celebration moment! 🎉**

---

## 🔷 TROUBLESHOOTING QUICK LINKS

If any check fails, try these:

| Problem | Solution |
|---------|----------|
| "command not found" for docker/npm/python | Install the missing tool (see DEPLOYMENT_BEGINNER.md) |
| "Cannot connect to port 3000" | Port already in use - change port or restart |
| "SUPABASE_URL not set" | Check .env file exists in right folder with right path |
| "Cannot connect to database" | Run migrations.sql again, verify Supabase URL is correct |
| "WebSocket connection failed" | Check VITE_API_URL points to right backend URL |
| Red errors in browser console | Scroll to top of console to see first error, search DEPLOYMENT_FAQ.md |

**For anything else:** Check [DEPLOYMENT_BEGINNER.md](DEPLOYMENT_BEGINNER.md) → "Common Problems & Solutions"

---

## 📝 NOTES SECTION (for your own tracking)

Write notes as you go:

```
What I tried:
- Started backend ✓
- Started frontend ✓
- Tested trades ✓

Issues encountered:
- None so far!

Time spent:
- Setup: 5 min
- Database: 3 min
- Deployment: 12 min
- Testing: 3 min
TOTAL: 23 minutes
```

---

**Once you finish this checklist, you're deployed and ready! Share the URL with players.** 🚀
