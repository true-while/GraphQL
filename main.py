#!/usr/bin/env python3
"""
GitHub GraphQL Demo Application

A command-line tool to explore GitHub user data using GraphQL API.
Requires a GitHub Personal Access Token.
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv
from github_client import GitHubGraphQLClient
from queries.github_queries import (
    USER_PROFILE_QUERY,
    REPOSITORIES_QUERY,
    PULL_REQUESTS_QUERY,
    ISSUES_QUERY,
    RECENT_COMMITS_QUERY,
    LICENSE_USAGE_QUERY,
    ORG_LICENSE_USAGE_QUERY,
    ENTERPRISE_ORG_SEAT_USAGE_QUERY,
    VIEWER_ORG_SEAT_USAGE_QUERY
)


class GitHubDemoApp:
    """Main application for GitHub GraphQL demo"""
    
    def __init__(self):
        """Initialize the demo app"""
        load_dotenv()
        
        self.token = os.getenv("GITHUB_TOKEN")
        if not self.token:
            print("Error: GITHUB_TOKEN environment variable not set")
            print("Please create a .env file with your GitHub token")
            sys.exit(1)
        
        self.client = GitHubGraphQLClient(self.token)
    
    def display_header(self, title: str):
        """Display a formatted header"""
        print("\n" + "=" * 60)
        print(f"  {title}")
        print("=" * 60 + "\n")
    
    def get_user_login(self) -> str:
        """Get the authenticated user's login"""
        query = "{ viewer { login } }"
        try:
            result = self.client.execute(query)
            return result["viewer"]["login"]
        except Exception as e:
            print(f"Error fetching authenticated user: {e}")
            sys.exit(1)
    
    def show_user_profile(self, login: str):
        """Display user profile information"""
        self.display_header(f"User Profile: {login}")
        
        try:
            result = self.client.execute(USER_PROFILE_QUERY, {"login": login})
            user = result["user"]
            
            print(f"Name:           {user.get('name', 'N/A')}")
            print(f"Login:          {user['login']}")
            print(f"Bio:            {user.get('bio', 'N/A')}")
            print(f"Email:          {user.get('email', 'N/A')}")
            print(f"Location:       {user.get('location', 'N/A')}")
            print(f"Member Since:   {user['createdAt'][:10]}")
            print(f"Followers:      {user['followers']['totalCount']}")
            print(f"Following:      {user['following']['totalCount']}")
            print(f"Public Repos:   {user['repositories']['totalCount']}")
            
        except Exception as e:
            print(f"Error fetching user profile: {e}")
    
    def show_repositories(self, login: str, limit: int = 10):
        """Display repositories"""
        self.display_header(f"Top {limit} Repositories for {login}")
        
        try:
            result = self.client.execute(REPOSITORIES_QUERY, {"login": login, "first": limit})
            repos = result["user"]["repositories"]["nodes"]
            
            for i, repo in enumerate(repos, 1):
                print(f"\n{i}. {repo['name']}")
                print(f"   URL:        {repo['url']}")
                print(f"   Private:    {repo['isPrivate']}")
                print(f"   Language:   {repo['primaryLanguage']['name'] if repo['primaryLanguage'] else 'N/A'}")
                print(f"   Stars:      {repo['stargazerCount']}")
                print(f"   Forks:      {repo['forkCount']}")
                print(f"   Updated:    {repo['updatedAt'][:10]}")
                if repo['description']:
                    print(f"   Desc:       {repo['description'][:60]}...")
            
        except Exception as e:
            print(f"Error fetching repositories: {e}")
    
    def show_pull_requests(self, login: str, limit: int = 10):
        """Display pull requests"""
        self.display_header(f"Recent Pull Requests by {login}")
        
        try:
            result = self.client.execute(PULL_REQUESTS_QUERY, {"login": login, "first": limit})
            prs = result["user"]["pullRequests"]["nodes"]
            
            if not prs:
                print("No pull requests found.")
                return
            
            for i, pr in enumerate(prs, 1):
                status_icon = "✓" if pr["state"] == "MERGED" else ("✗" if pr["state"] == "CLOSED" else "●")
                print(f"\n{i}. [{status_icon}] {pr['title']}")
                print(f"   Repo:   {pr['repository']['owner']['login']}/{pr['repository']['name']}")
                print(f"   State:  {pr['state']}")
                print(f"   URL:    {pr['url']}")
                print(f"   Created: {pr['createdAt'][:10]}")
            
        except Exception as e:
            print(f"Error fetching pull requests: {e}")
    
    def show_issues(self, login: str, limit: int = 10):
        """Display issues"""
        self.display_header(f"Recent Issues by {login}")
        
        try:
            result = self.client.execute(ISSUES_QUERY, {"login": login, "first": limit})
            issues = result["user"]["issues"]["nodes"]
            
            if not issues:
                print("No issues found.")
                return
            
            for i, issue in enumerate(issues, 1):
                status_icon = "✓" if issue["state"] == "CLOSED" else "●"
                print(f"\n{i}. [{status_icon}] {issue['title']}")
                print(f"   Repo:   {issue['repository']['owner']['login']}/{issue['repository']['name']}")
                print(f"   State:  {issue['state']}")
                print(f"   URL:    {issue['url']}")
                print(f"   Created: {issue['createdAt'][:10]}")
            
        except Exception as e:
            print(f"Error fetching issues: {e}")
    
    def show_recent_commits(self, login: str):
        """Display recent commits"""
        self.display_header(f"Recent Commits by {login}")
        
        try:
            result = self.client.execute(RECENT_COMMITS_QUERY, {"login": login})
            repos = result["user"]["repositories"]["nodes"]
            
            total_commits = 0
            for repo in repos:
                repo_name = repo["name"]
                branch = repo.get("defaultBranchRef")
                
                if not branch:
                    print(f"\n{repo_name}: (No commits found)")
                    continue
                
                commits = branch["target"]["history"]["nodes"]
                print(f"\n{repo_name}: ({len(commits)} recent commits)")
                
                for commit in commits:
                    total_commits += 1
                    print(f"  • {commit['oid'][:7]} - {commit['message'].split(chr(10))[0][:50]}")
                    print(f"    {commit['committedDate'][:10]}")
            
            print(f"\nTotal commits shown: {total_commits}")
            
        except Exception as e:
            print(f"Error fetching commits: {e}")
    
    def show_license_usage(self, login: str, limit: int = 20):
        """Display license usage for repositories"""
        self.display_header(f"License Usage for {login}")
        
        try:
            result = self.client.execute(LICENSE_USAGE_QUERY, {"login": login, "first": limit})
            repos = result["user"]["repositories"]["nodes"]
            
            # Aggregate license data
            license_stats = {}
            no_license_count = 0
            
            for repo in repos:
                license_info = repo.get("licenseInfo")
                if license_info:
                    license_name = license_info.get("name", "Unknown")
                    spdx_id = license_info.get("spdxId", "N/A")
                    
                    if license_name not in license_stats:
                        license_stats[license_name] = {
                            "count": 0,
                            "spdxId": spdx_id,
                            "repos": [],
                            "url": license_info.get("url")
                        }
                    
                    license_stats[license_name]["count"] += 1
                    license_stats[license_name]["repos"].append({
                        "name": repo["name"],
                        "url": repo["url"],
                        "stars": repo["stargazerCount"],
                        "private": repo["isPrivate"]
                    })
                else:
                    no_license_count += 1
            
            # Display summary
            print(f"Total repositories analyzed: {len(repos)}")
            print(f"Repositories with licenses: {len(license_stats)}")
            print(f"Repositories without licenses: {no_license_count}\n")
            
            # Sort by count
            sorted_licenses = sorted(license_stats.items(), key=lambda x: x[1]["count"], reverse=True)
            
            print("=" * 60)
            print("License Distribution:")
            print("=" * 60)
            
            for license_name, stats in sorted_licenses:
                percentage = (stats["count"] / len(repos)) * 100
                print(f"\n📜 {license_name} ({stats['spdxId']})")
                print(f"   Count: {stats['count']} ({percentage:.1f}%)")
                print(f"   Info: {stats['url']}")
                print(f"   Repositories:")
                for repo_info in stats["repos"]:
                    private_indicator = "🔒" if repo_info["private"] else "🌐"
                    print(f"     • {private_indicator} {repo_info['name']} ⭐ {repo_info['stars']}")
                    print(f"       {repo_info['url']}")
            
            if no_license_count > 0:
                print(f"\n📭 No License")
                print(f"   Count: {no_license_count} ({(no_license_count/len(repos)*100):.1f}%)")
            
        except Exception as e:
            print(f"Error fetching license information: {e}")
    
    def show_org_license_usage(self, org_name: str, limit: int = 20):
        """Display license usage for organization repositories"""
        self.display_header(f"Organization License Usage: {org_name}")
        
        try:
            result = self.client.execute(ORG_LICENSE_USAGE_QUERY, {"orgName": org_name, "first": limit})
            repos = result["organization"]["repositories"]["nodes"]
            
            # Aggregate license data
            license_stats = {}
            no_license_count = 0
            
            for repo in repos:
                license_info = repo.get("licenseInfo")
                if license_info:
                    license_name = license_info.get("name", "Unknown")
                    spdx_id = license_info.get("spdxId", "N/A")
                    
                    if license_name not in license_stats:
                        license_stats[license_name] = {
                            "count": 0,
                            "spdxId": spdx_id,
                            "repos": [],
                            "url": license_info.get("url")
                        }
                    
                    license_stats[license_name]["count"] += 1
                    license_stats[license_name]["repos"].append({
                        "name": repo["name"],
                        "url": repo["url"],
                        "stars": repo["stargazerCount"],
                        "private": repo["isPrivate"]
                    })
                else:
                    no_license_count += 1
            
            # Display summary
            print(f"Total repositories analyzed: {len(repos)}")
            print(f"Repositories with licenses: {len(license_stats)}")
            print(f"Repositories without licenses: {no_license_count}\n")
            
            # Sort by count
            sorted_licenses = sorted(license_stats.items(), key=lambda x: x[1]["count"], reverse=True)
            
            print("=" * 60)
            print("License Distribution:")
            print("=" * 60)
            
            for license_name, stats in sorted_licenses:
                percentage = (stats["count"] / len(repos)) * 100
                print(f"\n📜 {license_name} ({stats['spdxId']})")
                print(f"   Count: {stats['count']} ({percentage:.1f}%)")
                print(f"   Info: {stats['url']}")
                print(f"   Repositories:")
                for repo_info in stats["repos"]:
                    private_indicator = "🔒" if repo_info["private"] else "🌐"
                    print(f"     • {private_indicator} {repo_info['name']} ⭐ {repo_info['stars']}")
                    print(f"       {repo_info['url']}")
            
            if no_license_count > 0:
                print(f"\n📭 No License")
                print(f"   Count: {no_license_count} ({(no_license_count/len(repos)*100):.1f}%)")
            
        except Exception as e:
            print(f"Error fetching organization license information: {e}")
    
    def compare_licenses_across_instances(self, logins: list):
        """Compare license usage across multiple GitHub users/instances"""
        self.display_header(f"License Comparison Across {len(logins)} Instances")
        
        all_stats = {}
        
        # Fetch data from each instance
        for login in logins:
            print(f"Fetching license data for {login}...")
            try:
                result = self.client.execute(LICENSE_USAGE_QUERY, {"login": login, "first": 20})
                repos = result["user"]["repositories"]["nodes"]
                
                instance_stats = {}
                for repo in repos:
                    license_info = repo.get("licenseInfo")
                    license_name = license_info.get("name", "No License") if license_info else "No License"
                    
                    if license_name not in instance_stats:
                        instance_stats[license_name] = 0
                    instance_stats[license_name] += 1
                
                all_stats[login] = instance_stats
            except Exception as e:
                print(f"  Error fetching data for {login}: {e}")
                all_stats[login] = {}
        
        print("\n" + "=" * 60)
        print("Cross-Instance License Comparison")
        print("=" * 60 + "\n")
        
        # Get all unique licenses
        all_licenses = set()
        for instance_stats in all_stats.values():
            all_licenses.update(instance_stats.keys())
        
        all_licenses = sorted(all_licenses)
        
        # Create comparison table
        print(f"{'License':<30} | {' | '.join(logins)}")
        print("-" * (32 + len(logins) * 12))
        
        for license_name in all_licenses:
            counts = []
            for login in logins:
                count = all_stats[login].get(license_name, 0)
                counts.append(str(count).rjust(10))
            print(f"{license_name:<30} | {' | '.join(counts)}")
        
        print("\n" + "=" * 60)
        print("Summary Statistics")
        print("=" * 60)
        
        for login in logins:
            total_repos = sum(all_stats[login].values())
            most_common_license = max(all_stats[login].items(), key=lambda x: x[1])
            print(f"\n{login}:")
            print(f"  Total repositories: {total_repos}")
            print(f"  Most common license: {most_common_license[0]} ({most_common_license[1]} repos)")
    
    def show_enterprise_org_seat_usage(self, enterprise_slug: str, limit: int = 50):
        """Display organization seat usage within an enterprise"""
        self.display_header(f"Enterprise Organization Overview: {enterprise_slug}")
        
        try:
            result = self.client.execute(
                ENTERPRISE_ORG_SEAT_USAGE_QUERY,
                {"enterpriseSlug": enterprise_slug, "first": limit}
            )
            
            enterprise = result["enterprise"]
            organizations = enterprise["organizations"]["nodes"]
            
            print(f"Enterprise: {enterprise['name']}")
            print(f"Total organizations: {len(organizations)}\n")
            
            # Aggregate statistics
            total_members = 0
            total_repos = 0
            org_data = []
            
            for org in organizations:
                members = org.get("members", {}).get("totalCount", 0)
                repos = org.get("repositories", {}).get("totalCount", 0)
                
                total_members += members
                total_repos += repos
                
                org_data.append({
                    "name": org["name"],
                    "login": org["login"],
                    "url": org["url"],
                    "members": members,
                    "repos": repos
                })
            
            # Sort by members descending
            org_data.sort(key=lambda x: x["members"], reverse=True)
            
            # Display summary
            print("=" * 80)
            print("Enterprise-Wide Summary")
            print("=" * 80)
            print(f"Total Members:      {total_members}")
            print(f"Total Repositories: {total_repos}")
            print()
            
            # Display details for each organization
            print("=" * 80)
            print("Organization Details")
            print("=" * 80)
            print(f"{'Organization':<20} | {'Members':<12} | {'Repositories':<15} | {'URL':<40}")
            print("-" * 95)
            
            for org in org_data:
                url_short = org['url'].replace('https://github.com/', '')[:35]
                print(f"{org['name']:<20} | {org['members']:<12} | {org['repos']:<15} | {url_short:<40}")
            
            print("\n" + "=" * 80)
            print("📊 Key Metrics")
            print("=" * 80)
            print(f"Average members per org: {total_members / len(organizations):.1f}" if organizations else "No organizations found")
            print(f"Average repos per org: {total_repos / len(organizations):.1f}" if organizations else "")
            
            # Find largest organization
            if org_data:
                largest = org_data[0]
                print(f"Largest organization: {largest['name']} ({largest['members']} members)")
            
        except Exception as e:
            print(f"Error fetching enterprise organization information: {e}")
            print("\nTips:")
            print("- Enterprise slug is case-sensitive")
            print("- Your token may not have enterprise access permissions")
            print("- Some enterprise data may require additional API scopes")
    
    def show_viewer_organizations(self):
        """Display organizations where authenticated user is a member"""
        self.display_header("Your Organizations")
        
        try:
            result = self.client.execute(VIEWER_ORG_SEAT_USAGE_QUERY)
            
            viewer = result["viewer"]
            organizations = viewer["organizations"]["nodes"]
            
            print(f"Authenticated as: {viewer['login']}")
            print(f"Member of {len(organizations)} organizations\n")
            
            if not organizations:
                print("You are not a member of any organizations.")
                return
            
            # Organize data
            org_data = []
            
            for org in organizations:
                members = org.get("members", {}).get("totalCount", 0)
                repos = org.get("repositories", {}).get("totalCount", 0)
                
                org_data.append({
                    "name": org["name"],
                    "login": org["login"],
                    "url": org["url"],
                    "members": members,
                    "repos": repos
                })
            
            # Sort by members descending
            org_data.sort(key=lambda x: x["members"], reverse=True)
            
            # Display table
            print("=" * 90)
            print(f"{'Organization':<25} | {'Members':<12} | {'Repositories':<15}")
            print("-" * 90)
            
            total_members = 0
            total_repos = 0
            
            for org in org_data:
                print(f"{org['name']:<25} | {org['members']:<12} | {org['repos']:<15}")
                total_members += org['members']
                total_repos += org['repos']
            
            print("-" * 90)
            print(f"{'TOTAL':<25} | {total_members:<12} | {total_repos:<15}")
            
        except Exception as e:
            print(f"Error fetching your organizations: {e}")
    
    def show_menu(self):
        """Display main menu"""
        self.display_header("GitHub GraphQL Demo Application")
        print("Select an option:")
        print("  1. Show user profile")
        print("  2. Show repositories")
        print("  3. Show pull requests")
        print("  4. Show issues")
        print("  5. Show recent commits")
        print("  6. Show license usage (user)")
        print("  7. Show license usage (organization)")
        print("  8. Compare licenses across multiple instances")
        print("  9. Show your organizations")
        print("  10. Show enterprise organization overview")
        print("  11. Full report")
        print("  0. Exit")
        print()
    
    def run_interactive(self):
        """Run in interactive mode"""
        login = self.get_user_login()
        print(f"\nAuthenticated as: {login}\n")
        
        try:
            while True:
                self.show_menu()
                choice = input("Enter your choice (0-11): ").strip()
                
                if choice == "0":
                    print("\nGoodbye!")
                    break
                elif choice == "1":
                    self.show_user_profile(login)
                elif choice == "2":
                    self.show_repositories(login)
                elif choice == "3":
                    self.show_pull_requests(login)
                elif choice == "4":
                    self.show_issues(login)
                elif choice == "5":
                    self.show_recent_commits(login)
                elif choice == "6":
                    self.show_license_usage(login)
                elif choice == "7":
                    org_name = input("Enter organization name: ").strip()
                    if org_name:
                        self.show_org_license_usage(org_name)
                elif choice == "8":
                    user_input = input("Enter comma-separated usernames (e.g., user1,user2,user3): ").strip()
                    if user_input:
                        logins = [u.strip() for u in user_input.split(",")]
                        self.compare_licenses_across_instances(logins)
                elif choice == "9":
                    self.show_viewer_organizations()
                elif choice == "10":
                    enterprise_slug = input("Enter enterprise slug: ").strip()
                    if enterprise_slug:
                        self.show_enterprise_org_seat_usage(enterprise_slug)
                elif choice == "11":
                    self.show_user_profile(login)
                    self.show_repositories(login)
                    self.show_pull_requests(login)
                    self.show_issues(login)
                    self.show_recent_commits(login)
                    self.show_license_usage(login)
                    self.show_viewer_organizations()
                else:
                    print("Invalid choice. Please try again.")
        except KeyboardInterrupt:
            print("\n\n⏹️  Program interrupted by user.")
            print("Goodbye!")
    
    def run_demo(self):
        """Run a complete demo"""
        login = self.get_user_login()
        print(f"\n🚀 Starting GitHub GraphQL Demo for user: {login}\n")
        
        try:
            self.show_user_profile(login)
            self.show_repositories(login, 5)
            self.show_pull_requests(login, 5)
            self.show_issues(login, 5)
            self.show_recent_commits(login)
            
            print("\n" + "=" * 60)
            print("✓ Demo completed!")
            print("=" * 60 + "\n")
        except KeyboardInterrupt:
            print("\n\n⏹️  Demo interrupted by user.")
            print("Goodbye!")


def main():
    """Main entry point"""
    try:
        app = GitHubDemoApp()
        
        if len(sys.argv) > 1 and sys.argv[1] == "--demo":
            # Run non-interactive demo
            app.run_demo()
        else:
            # Run interactive mode
            app.run_interactive()
    except KeyboardInterrupt:
        print("\n\n⏹️  Program interrupted by user.")
        print("Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
