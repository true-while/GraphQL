# GitHub GraphQL Demo Application

A Python command-line application demonstrating the use of GitHub's GraphQL API to explore user profile, repositories, pull requests, issues, and commits.

## Features

- 🔍 Query user profile information
- 📚 Browse user repositories with metadata
- 🔀 View pull requests history
- 🐛 Check open/closed issues
- 💾 Display recent commits across repositories
- 📜 **Analyze license usage across repositories**
- **🔄 Compare licenses across multiple GitHub instances**
- **💺 Monitor organization seat usage within enterprises**
- 🎯 Interactive menu-driven interface
- 📊 Full report generation

## Prerequisites

- Python 3.7 or higher
- A GitHub Personal Access Token (for authentication)

## Setup Instructions

### 1. Get Your GitHub Personal Access Token

1. Go to [GitHub Settings → Developer Settings → Personal Access Tokens](https://github.com/settings/tokens)
2. Click "Generate new token"
3. Give it a name (e.g., "GraphQL Demo")
4. Select scopes:
   - `public_repo` - to read public repositories
   - `repo` - to read private repositories (if needed)
   - `read:user` - to read user profile data
5. Click "Generate token"
6. **Copy the token** (you won't be able to see it again)

### 2. Configure Environment

1. Clone or download this application
2. Create a `.env` file in the project root directory

#### Creating the `.env` File

Create a new file named `.env` in the root of the project with the following content:

```env
# GitHub API Configuration
GITHUB_TOKEN=ghp_your_personal_access_token_here

# Optional: GitHub Enterprise Configuration (if using GitHub Enterprise)
# GITHUB_ENTERPRISE_URL=https://your-enterprise.github.com/api/graphql
# ENTERPRISE_TOKEN=your_enterprise_token_here
```

**Step-by-step:**
1. In the project root directory, create a new file named `.env` (no extension)
2. Add the `GITHUB_TOKEN` variable with your Personal Access Token from Step 1
3. Save the file
4. **Important:** Do not commit this file to version control - add `.env` to `.gitignore`

**Example `.env` file:**
```env
GITHUB_TOKEN=ghp_abc123def456ghi789jkl012mno345pqr
```

The application will automatically load this token when running.

### 3. Install Dependencies

```bash
# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

## Usage

### Interactive Mode (Default)

```bash
python main.py
```

This launches an interactive menu where you can:
- View your profile information
- Browse your repositories
- Check your pull requests
- See your issues
- View recent commits
- Generate a full report

### Demo Mode

Run a complete non-interactive report:

```bash
python main.py --demo
```

This will display:
1. Your user profile
2. Your 5 most recent repositories
3. Your 5 most recent pull requests
4. Your 5 most recent issues
5. Your recent commits

### License Analysis Features

The application includes powerful tools for analyzing license usage:

#### 1. View User License Usage
In interactive mode, select option 6 to see license distribution for your repositories:
- Total repositories with/without licenses
- License breakdown by type
- Percentage distribution
- Repository details for each license

#### 2. View Organization License Usage
In interactive mode, select option 7 to analyze an organization's repositories:
- Enter the organization name when prompted
- Get license statistics for all public organization repos
- Identify licensing compliance across teams

#### 3. Compare Licenses Across Multiple Instances
In interactive mode, select option 8 to compare license usage:
- Enter multiple GitHub usernames (comma-separated)
- See side-by-side comparison of license usage
- Identify trends across different developers/organizations
- Export comparison data

Example usage:
```
Enter comma-separated usernames: torvalds,gvanrossum,sindresorhus
```

#### 4. Monitor Organization Seat Usage (Enterprise)
In interactive mode, select option 9 to view seat allocation across organizations:
- Enter your enterprise slug when prompted
- See total seats, used seats, and available seats per organization
- Identify organizations with high seat usage (>80%)
- Get enterprise-wide seat allocation statistics
- Monitor for capacity planning

Example usage:
```
Enter enterprise slug: my-company-enterprise
```

This feature shows:
- 📊 Total seats per organization
- 📈 Usage percentages with visual indicators
- ⚠️ High-usage alerts for organizations exceeding 80% capacity
- 💡 Available seats for growth

## Project Structure

```
github-graphql-demo/
├── main.py                      # Main application entry point
├── github_client.py            # GitHub GraphQL API client
├── queries/
│   └── github_queries.py       # GraphQL query definitions
├── requirements.txt            # Python dependencies
├── .env.example               # Example environment file
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

## GraphQL Queries Included

- **User Profile Query**: Fetches user info, followers, and repository count
- **Repositories Query**: Gets user's repositories with stars, forks, and language info
- **Pull Requests Query**: Lists user's pull requests with state and repository info
- **Issues Query**: Shows user's issues with state and repository info
- **Recent Commits Query**: Displays recent commits across top 5 repositories
- **License Usage Query**: Analyzes licenses across user repositories with distribution statistics
- **Organization License Query**: Fetches license information for organization repositories
- **License Comparison Query**: Compares license usage across multiple GitHub users/instances
- **Enterprise Organization Seat Usage Query**: Monitors seat allocation across organizations within an enterprise

## GitHub GraphQL API Resources

- [GitHub GraphQL API Documentation](https://docs.github.com/en/graphql)
- [GitHub GraphQL Explorer](https://docs.github.com/en/graphql/overview/explorer)
- [GraphQL Introduction](https://graphql.org/)

## Troubleshooting

### "GITHUB_TOKEN environment variable not set"
- Make sure you've created a `.env` file with your token
- Verify the token is valid and hasn't expired

### "Unauthorized" or "401" errors
- Check that your token has the correct scopes
- Ensure the token hasn't been revoked

### "Resource not found" errors
- Some queries may return no data if you have no repositories, PRs, or issues
- This is expected and the app handles it gracefully

## Security Notes

- **Never commit your `.env` file** - it's in `.gitignore` for this reason
- **Never share your Personal Access Token**
- Tokens in `.env` are only for local development
- For production use, consider using environment variables from your CI/CD system

## Examples

### Running the interactive menu
```bash
$ python main.py
============================================================
  GitHub GraphQL Demo Application
============================================================

Select an option:
  1. Show user profile
  2. Show repositories
  3. Show pull requests
  4. Show issues
  5. Show recent commits
  6. Full report
  0. Exit

Enter your choice (0-6): 1
```

### Running the demo
```bash
$ python main.py --demo
🚀 Starting GitHub GraphQL Demo for user: your-username
============================================================
  User Profile: your-username
============================================================
...
```

## API Rate Limiting

GitHub GraphQL API has rate limits:
- **Authenticated users**: 5,000 points per hour
- Each query costs a certain number of points based on complexity
- The demo app makes limited queries and shouldn't hit rate limits

## License

This is a demonstration application for educational purposes.

## Support

For issues with the app, check:
1. Your GitHub token is valid
2. You have internet connectivity
3. GitHub's API status: https://www.githubstatus.com/

For questions about GitHub's GraphQL API, refer to the [official documentation](https://docs.github.com/en/graphql).
