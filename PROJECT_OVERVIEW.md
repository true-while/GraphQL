# GitHub GraphQL Demo Application - Project Overview

## **Project Description**

This is a **GitHub GraphQL Demo Application** - a Python command-line tool that demonstrates how to use GitHub's GraphQL API to explore and analyze GitHub data.

---

## **What It Does**

### **Core Features**

1. **User Profile Analysis** 
   - Retrieves your GitHub profile info (name, bio, followers, etc.)

2. **Repository Browsing** 
   - Lists your repositories with metadata (stars, forks, language, description)

3. **Pull Requests Tracking** 
   - Shows your recent PRs with status and repository info

4. **Issues Management** 
   - Displays open/closed issues you've created

5. **Commit History** 
   - Shows recent commits across your repositories

6. **License Analysis** 
   - Analyzes license usage across your repos and organizations

7. **Organization Overview** 
   - Shows organizations you belong to with member/repo counts

8. **Enterprise Monitoring** 
   - Tracks organization usage within enterprises (for enterprise users)

---

## **How It Works**



### **Demo Mode**
```bash
python main.py --demo
```
- Runs automatically showing sample data
- No menu interaction needed
- Good for presentations or quick testing

### **Examples**
```bash
python examples.py
```
- 7 practical examples showing different queries
- Demonstrates license analysis across multiple GitHub users
- Shows how to use the GraphQL client

---

## **Key Technologies**

- **GraphQL API** - GitHub's GraphQL endpoint for querying data
- **Python** - Language for implementation
- **Authentication** - Personal Access Token stored in `.env` file
- **No Database** - All data queried live from GitHub

---

## **Main Use Cases**

✅ Learning GitHub GraphQL API  
✅ Monitoring your repository activity  
✅ Tracking licenses across your projects  
✅ Understanding organization structure  
✅ Analyzing team contributions  

---

## **Project Structure**

```
github-graphql-demo/
├── main.py                      # Main application entry point
├── github_client.py             # GitHub GraphQL API client
├── examples.py                  # Quick start examples
├── queries/
│   └── github_queries.py        # GraphQL query definitions
├── requirements.txt             # Python dependencies
├── .env.example                 # Example environment file
├── .gitignore                   # Git ignore rules
├── README.md                    # Setup and usage guide
└── PROJECT_OVERVIEW.md          # This file
```

---

## **GraphQL Queries Included**

### User & Repository Queries
- **User Profile Query** - Fetches user info, followers, and repository count
- **Repositories Query** - Gets user's repositories with stars, forks, and language info
- **Pull Requests Query** - Lists user's pull requests with state and repository info
- **Issues Query** - Shows user's issues with state and repository info
- **Recent Commits Query** - Displays recent commits across top 5 repositories

### License & Organization Queries
- **License Usage Query** - Analyzes licenses across user repositories with distribution statistics
- **Organization License Query** - Fetches license information for organization repositories
- **License Comparison Query** - Compares license usage across multiple GitHub users/instances
- **Enterprise Organization Seat Usage Query** - Monitors seat allocation across organizations within an enterprise
- **Viewer Organization Query** - Shows organizations where authenticated user is a member

---

## **Interactive Menu Options**

```
1. Show user profile
2. Show repositories
3. Show pull requests
4. Show issues
5. Show recent commits
6. Show license usage (user)
7. Show license usage (organization)
8. Compare licenses across multiple instances
9. Show your organizations
10. Show enterprise organization overview
11. Full report
0. Exit
```

---

## **Getting Started**

### 1. Get GitHub Personal Access Token
1. Go to [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Generate new token with scopes: `public_repo`, `repo`, `read:user`
3. Copy the token

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env and add: GITHUB_TOKEN=your_token_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
# Interactive mode
python main.py

# Demo mode
python main.py --demo

# Examples
python examples.py
```

---

## **Example Usage**

### Check Your Organizations
```
Select option: 9
```
View all organizations where you're a member with member and repository counts.

### Analyze License Usage
```
Select option: 6
```
See which licenses are used across your repositories with percentage breakdowns.

### Compare Developers
```
Select option: 8
Enter comma-separated usernames: torvalds,gvanrossum,sindresorhus
```
Compare license usage between multiple GitHub developers side-by-side.

---

## **Error Handling**

The application includes graceful error handling:
- ✅ Catches KeyboardInterrupt (Ctrl+C) gracefully
- ✅ Validates GraphQL queries
- ✅ Handles missing or invalid data
- ✅ Provides helpful error messages

---

## **Requirements**

- Python 3.7+
- GitHub Personal Access Token
- Internet connectivity
- Dependencies: `requests`, `python-dotenv`

---

## **Key Features Highlights**

🔍 **Real-time Data** - Queries live GitHub data, no caching  
🔐 **Secure** - Uses personal access tokens for authentication  
📊 **Analytics** - Aggregates and displays statistics  
🎯 **User-Friendly** - Menu-driven interactive interface  
📚 **Educational** - Great for learning GraphQL API  
🚀 **Production-Ready** - Proper error handling and edge cases  

---

## **Learning Outcomes**

After using this application, you'll understand:
- How to authenticate with GitHub GraphQL API
- How to write GraphQL queries
- How to handle GraphQL responses in Python
- How to aggregate and analyze API data
- Best practices for API client design

---

## **Support & Documentation**

- **GitHub GraphQL API**: https://docs.github.com/en/graphql
- **GitHub GraphQL Explorer**: https://docs.github.com/en/graphql/overview/explorer
- **GraphQL Introduction**: https://graphql.org/

---

## **License**

This is a demo/educational project. Use it freely for learning purposes.
