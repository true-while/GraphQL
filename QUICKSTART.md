# Quick Start Guide

Get your GitHub GraphQL demo up and running in 5 minutes!

## ⚡ Quick Setup (5 minutes)

### Step 1: Get Your GitHub Token (2 minutes)

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token"**
3. Give it a name like `GitHub GraphQL Demo`
4. **Select these scopes:**
   - ✓ `public_repo`
   - ✓ `repo` (if you have private repos)
   - ✓ `read:user`
5. Click **"Generate token"**
6. **COPY the token** (you can't see it again!)

### Step 2: Configure Environment (1 minute)

**Option A: Automatic (Windows PowerShell)**
```powershell
cp .env.example .env
# Edit .env and paste your token
```

**Option B: Manual**
1. Duplicate `.env.example` and rename to `.env`
2. Open `.env` in a text editor
3. Replace `your_github_token_here` with your actual token
4. Save the file

### Step 3: Install Dependencies (2 minutes)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 🚀 Run Your First Demo

### Option 1: Automated Demo Report
```bash
python main.py --demo
```

Shows your profile, top repositories, recent PRs, issues, and commits.

### Option 2: Interactive Menu
```bash
python main.py
```

Choose what you want to explore:
1. User Profile
2. Repositories
3. Pull Requests
4. Issues
5. Recent Commits
6. Full Report
0. Exit

### Option 3: Run Examples
```bash
python examples.py
```

See 4 practical examples of using the GraphQL client.

## 📚 What You Can Query

- **User Profile**: Name, bio, followers, following count
- **Repositories**: Name, description, stars, forks, language, privacy
- **Pull Requests**: Title, state, URL, date, repository
- **Issues**: Title, state, URL, date, repository
- **Commits**: Recent commits across repositories

## 🔗 Learn More

- [GitHub GraphQL API Docs](https://docs.github.com/en/graphql)
- [GraphQL Explorer](https://docs.github.com/en/graphql/overview/explorer) - Test queries interactively
- [GraphQL Basics](https://graphql.org/learn/)

## ❓ Troubleshooting

**Error: "GITHUB_TOKEN environment variable not set"**
- Make sure `.env` file exists with your token

**Error: "Unauthorized" or "401"**
- Verify your token is correct
- Check token hasn't expired
- Ensure it has right scopes

**Error: "Resource not found"**
- This means you have no data for that query (no repos, PRs, etc.)
- It's normal and the app handles it gracefully

**No data showing up?**
- Activate your virtual environment if using one
- Make sure you're in the project directory
- Check internet connection

## 📁 Project Files

```
github-graphql-demo/
├── main.py              ← Run this to start
├── setup.py             ← Run for first-time setup
├── examples.py          ← Run to see examples
├── github_client.py     ← GraphQL client code
├── queries/
│   └── github_queries.py ← GraphQL query definitions
├── .env                 ← Your token goes here
└── README.md            ← Full documentation
```

## 💡 Tips

- Keep your `.env` file secure - never commit it
- Your token is like a password - don't share it
- The demo makes limited API calls, so you won't hit rate limits
- You can query any GitHub user, not just yourself

## 🎯 What's Next?

After running the demo:
1. Modify the queries in `queries/github_queries.py`
2. Add new query types in `main.py`
3. Explore the [GitHub GraphQL API](https://docs.github.com/en/graphql/overview/explorer)
4. Build your own GraphQL tools!

---

**Stuck?** Check the full README.md for more detailed information.
