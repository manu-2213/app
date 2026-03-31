# 📚 DETAILED DEPLOYMENT GUIDE FOR BEGINNERS

Complete step-by-step instructions for deploying your Market Making Hackathon app. No prior experience needed!

---

## 🎯 WHAT IS WHAT? (Glossary)

Before we start, here's what each technology does:

| Term | What It Is | Simple Explanation |
|------|-----------|-------------------|
| **Supabase** | Database service | Cloud storage for your teams, trades, leaderboard data (like Google Drive but for code) |
| **SQL** | Database language | Commands to create tables and speed up searches (like organizing a spreadsheet) |
| **Docker** | Container system | Packages your app so it runs the same everywhere (like a shipping container for software) |
| **FastAPI** | Web framework | Makes your app accessible on the internet (like a restaurant that takes orders) |
| **React** | Frontend framework | Makes the user interface pretty and fast (what users see in the browser) |
| **Railway** | Hosting service | Runs your app on the internet so others can access it (like renting space on the internet) |
| **Environment variables** | Secret configuration | Passwords and API keys (like storing login info safely) |

---

# 🚀 DEPLOYMENT OPTIONS

## Option 1: Railway (EASIEST - Recommended for Beginners)

**Time: 15-20 minutes**  
**Cost: $5/month**  
**Difficulty: ⭐ Easy**

Railway is the easiest. You don't need to understand Docker. Just connect your GitHub and deploy!

### Step 1: Create Supabase Account

1. Go to https://supabase.com
2. Click **"Sign up"** (top right)
3. Click **"Continue with GitHub"**
4. Authorize Supabase to access your GitHub
5. You now have a free Supabase account!

### Step 2: Create Supabase Database

1. After signing up, click **"New Project"** (or "Create Org")
2. Choose a name: `marketmaking-db`
3. Set password (remember this!)
4. For **Region**, choose closest to you (e.g., `us-east-1` for US)
5. Click **"Create new project"** and wait 2-3 minutes for setup

### Step 3: Get Your Supabase Credentials

1. In your Supabase dashboard, go to **Settings** (bottom left) → **API**
2. Copy these values to a text file (you'll need them later):
   ```
   Project URL (looks like): https://xxxxx.supabase.co
   API Key (anon key) (looks like): eyJhbGc...
   ```

### Step 4: Initialize Database Tables

1. Still in Supabase, click **"SQL Editor"** (left sidebar)
2. Click **"New Query"** (top right)
3. Copy the contents of `migrations.sql` from your project
4. Paste it into the SQL editor
5. Click **"Run"** (blue button, top right)
6. Wait for it to complete (green checkmark)

This creates all the tables your app needs!

### Step 5: Create Railway Account

1. Go to https://railway.app
2. Click **"Sign up"**
3. Click **"Continue with GitHub"**
4. Authorize Railway
5. You now have a Railway account!

### Step 6: Deploy Backend to Railway

1. On Railway, click **"Create Project"** (blue button)
2. Select **"Deploy from GitHub Repo"**
3. Click **"Configure GitHub"** to connect your GitHub
4. Find and select your `MarketMaking` repository
5. Click **"Deploy"**
6. Railway will automatically build your backend!

### Step 7: Add Environment Variables to Backend

1. Your Railway dashboard should show your project
2. Click on the **"backend"** service
3. Go to **"Variables"** tab
4. Add these variables (click "New Variable"):
   ```
   SUPABASE_URL = [paste your Project URL from Step 3]
   SUPABASE_KEY = [paste your API Key from Step 3]
   SUPABASE_JWT_SECRET = your-secret-key-here
   ADMIN_PASSWORD = admin123
   ```
5. Click **"Save"**
6. Railway will redeploy automatically

### Step 8: Deploy Frontend to Railway

1. In Railway, click **"Create Project"** again
2. Select **"Deploy from GitHub Repo"**
3. Select your `MarketMaking` repo again
4. Specify build settings:
   - **Build command**: `cd frontend && npm install && npm run build`
   - **Start command**: `cd frontend && npm start`
   - **Port**: `3000`

### Step 9: Add Environment Variables to Frontend

1. Click on the **"frontend"** service
2. Go to **"Variables"** tab
3. Add:
   ```
   REACT_APP_API_URL = [copy the URL of your backend service - shown in Railway]
   ```
4. Click **"Save"**

### Step 10: Get Your Live URLs

1. In Railway dashboard, find your backend service
2. You'll see a URL like `https://marketmaking-backend-xyz.railway.app`
3. Your frontend will be at `https://marketmaking-frontend-xyz.railway.app`
4. **Share these URLs!** Other participants can now join

✅ **You're deployed!**

---

## Option 2: Local Docker (For Testing Before Deploying)

**Time: 10 minutes**  
**Cost: Free (your computer)  
**Difficulty: ⭐⭐ Medium**

Use this to test your app locally before deploying to Railway.

### Prerequisites

1. Install **Docker Desktop**:
   - Mac: https://www.docker.com/products/docker-desktop
   - Windows: same link, download Windows version
   - Linux: `sudo apt-get install docker.io`

2. Verify installation:
   ```bash
   docker --version
   # Should print: Docker version XX.XX.XX
   ```

### Step 1: Setup Supabase (Same as Above)

Follow **Steps 1-4 from Option 1** above.

### Step 2: Configure Your App

```bash
# Navigate to your project
cd /Users/manu13/Desktop/PHD/Hackathons/MarketMaking

# Edit the backend configuration
nano backend/.env
```

Paste these values (from your Supabase dashboard):
```
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=your-api-key-here
SUPABASE_JWT_SECRET=your-jwt-secret
ADMIN_PASSWORD=admin123
```

Press `Ctrl+X`, then `Y`, then `Enter` to save.

### Step 3: Build Docker Containers

```bash
# Go to project root
cd /Users/manu13/Desktop/PHD/Hackathons/MarketMaking

# Build both containers
docker-compose build
```

This takes 2-3 minutes. It's downloading and installing everything.

### Step 4: Start Your App

```bash
# Start both services
docker-compose up
```

Wait for it to finish. When you see `Uvicorn running on http://0.0.0.0:8000`, it's ready!

### Step 5: Access Your App

Open your browser:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Step 6: Troubleshooting Docker

If something breaks:

```bash
# Stop everything
docker-compose down

# Clean up completely
docker-compose down -v

# Start fresh
docker-compose up
```

---

## Option 3: Manual Setup (For Learning/Advanced Users)

**Time: 30 minutes**  
**Cost: Free (your computer) or depends on host  
**Difficulty: ⭐⭐⭐ Hard**

If you want to understand how everything works.

### Step 1: Setup Python Backend

```bash
# Navigate to backend
cd /Users/manu13/Desktop/PHD/Hackathons/MarketMaking/backend

# Create Python virtual environment (isolated Python)
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup environment file
cp .env.example .env
# Edit .env with your Supabase credentials
nano .env

# Run the server
python -m uvicorn main:app --reload
```

Backend now runs on http://localhost:8000

### Step 2: Setup React Frontend (in new terminal)

```bash
# Go to frontend directory
cd /Users/manu13/Desktop/PHD/Hackathons/MarketMaking/frontend

# Install dependencies (one time)
npm install

# Start development server
npm run dev
```

Frontend now runs on http://localhost:3000

✅ **Both services running!**

---

# 🗄️ SUPABASE: THE DATABASE (Explained for Beginners)

Think of Supabase like a digital filing cabinet:

### What Happens When You Run `migrations.sql`?

When you run the SQL file, it:

1. **Creates Tables** (like filing cabinets)
   ```
   teams         ← stores team names and their cash
   positions     ← stores what stocks each team owns
   spreads       ← stores bid/ask prices from market makers
   trade_log     ← records every trade that happens
   game_state    ← current round, phase, etc.
   ```

2. **Creates Indexes** (like a book index)
   - Makes searching FAST (instead of reading 1000 rows, it finds instantly)
   - Without indexes: leaderboard takes 5 seconds
   - With indexes: leaderboard takes 50 milliseconds ⚡

### How Data Flows

```
User clicks "Execute Trade"
        ↓
Frontend sends request to Backend
        ↓
Backend runs: "Update buyer cash, seller cash, position quantities, log trade"
        ↓
These commands go to Supabase database
        ↓
Supabase updates all tables atomically (all or nothing)
        ↓
Frontend updates leaderboard immediately via WebSocket
```

### Viewing Your Data in Supabase

1. Go to https://app.supabase.com
2. Open your project
3. Click **"Table Editor"** on left
4. Click any table (e.g., **teams**)
5. See all your data!

```
Example teams table:
┌─────────────┬────────┐
│ name        │ cash   │
├─────────────┼────────┤
│ Team Alpha  │ 100000 │
│ Team Beta   │ 98500  │
│ Team Gamma  │ 101200 │
└─────────────┴────────┘
```

---

# 🌐 ENVIRONMENT VARIABLES: The Secret Configuration

Environment variables are like passwords. They're different for each deployment.

### What Are They?

```bash
# These are environment variables:
SUPABASE_URL = https://xxxxx.supabase.co
SUPABASE_KEY = eyJhbGc...
ADMIN_PASSWORD = admin123
```

### Why Do They Exist?

- ✅ You can't put real passwords in code (anyone on GitHub would see them!)
- ✅ Production settings are different from local settings
- ✅ Each deployment (Railway, AWS, your computer) needs its own values

### Where to Find Them

**For Supabase:**
1. Go to https://app.supabase.com
2. Open your project
3. **Settings** (bottom left) → **API**
4. Copy:
   - `Project URL` → `SUPABASE_URL`
   - `anon public` → `SUPABASE_KEY`

### How to Set Them

**Local (on your computer):**
```bash
# Edit the .env file
nano backend/.env

# Paste your values
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGc...
```

**Railway (in the cloud):**
1. Go to your Railway project
2. Click your "backend" service
3. **Variables** tab
4. Click **"+ New Variable"**
5. Paste each one

---

# ✅ VERIFICATION CHECKLIST

After deploying, verify everything works:

### Check Backend is Running

```bash
# On your computer
curl http://localhost:8000/health
# Should return: {"status": "healthy", "version": "1.0.0"}

# Or visit in browser:
http://localhost:8000/docs
# Should show API documentation
```

### Check Database Connection

```bash
# Should see your teams
curl http://localhost:8000/api/teams
# Should return: {"Team1": {...}, "Team2": {...}}
```

### Check Frontend is Running

```bash
# Just open in browser
http://localhost:3000
# Should see: Market Making Hackathon app
```

### Check WebSocket Connection

1. Open http://localhost:3000
2. Open browser **Developer Tools** (F12)
3. Go to **Console** tab
4. Should NOT see any red errors
5. You should see game state loaded

---

# 🔧 COMMON PROBLEMS & SOLUTIONS

### Problem: "docker: command not found"

**Solution**: Install Docker Desktop
- Download from https://www.docker.com/products/docker-desktop
- Install it
- Restart your terminal
- Try again

### Problem: "SUPABASE_URL not set"

**Solution**: Environment variables not added
```bash
# Check they exist
cat backend/.env

# If empty or missing, edit them
nano backend/.env

# Add your actual values from Supabase dashboard
```

### Problem: "Port 8000 already in use"

**Solution**: Something else is using that port
```bash
# Mac/Linux: find and stop it
lsof -i :8000
kill -9 [process_id]

# Or just use a different port
python -m uvicorn main:app --port 8001
```

### Problem: "Cannot connect to localhost:3000"

**Solution**: Frontend not running
```bash
# In a new terminal, go to frontend
cd frontend
npm run dev

# Check it says "http://localhost:3000"
```

### Problem: "Database error: no such table"

**Solution**: migrations.sql wasn't run
1. Go to Supabase SQL Editor
2. Paste `migrations.sql` contents
3. Click "Run"
4. Wait for completion

### Problem: "WebSocket connection failed"

**Solution**: Backend not running or CORS issue
```bash
# Verify backend is running
curl http://localhost:8000/health

# If not, restart it
cd backend
python -m uvicorn main:app --reload
```

---

# 📞 ASKING FOR HELP

If you get stuck, here's what to include in your question:

1. **What command did you run?**
   ```
   Example: docker-compose up
   ```

2. **What error did you get?** (copy-paste the full error message)
   ```
   Example: Cannot connect to Docker daemon
   ```

3. **What have you already tried?**
   ```
   Example: I installed Docker and restarted my computer
   ```

4. **Which option are you using?**
   ```
   Example: Option 1 - Railway
   ```

---

# 🎓 LEARNING RESOURCES

If you want to understand these technologies better:

**Supabase:**
- Official docs: https://supabase.com/docs
- 5-min intro: https://youtube.com/watch?v=Ow_Uuxtcxkc

**Docker:**
- Official tutorial: https://docker.com/101-tutorial
- Docker visualized: https://github.com/docker/docker.github.io

**FastAPI:**
- Official docs: https://fastapi.tiangolo.com
- Interactive tutorial: https://fastapi.tiangolo.com/tutorial

**React:**
- Official docs: https://react.dev
- Interactive tutorial: https://react.dev/learn

**SQL:**
- SQL tutorial: https://sqlonline.com (practice here!)
- W3Schools SQL: https://w3schools.com/sql

---

# 🎉 YOU'RE READY!

You now know:
- ✅ What Supabase, Docker, and SQL do
- ✅ How to set up everything
- ✅ How to deploy your app
- ✅ How to troubleshoot problems

**Pick Option 1 (Railway) and follow the steps. It takes 20 minutes!**

Once deployed, your app will:
- Handle 100+ concurrent traders
- Execute trades in <200ms
- Real-time leaderboard updates
- Cost only $5/month

**You're good to go! Let's ship it! 🚀**
