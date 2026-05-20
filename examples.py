#!/usr/bin/env python3
"""
Quick start examples for GitHub GraphQL API
This script shows basic examples of how to use the GraphQL client
"""

from github_client import GitHubGraphQLClient
import os
from dotenv import load_dotenv


def example_1_simple_query():
    """Example 1: Simple query to get your username"""
    print("\n" + "=" * 60)
    print("Example 1: Simple Query - Get Your Username")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    query = """
    {
        viewer {
            login
            name
            bio
        }
    }
    """
    
    result = client.execute(query)
    viewer = result["viewer"]
    
    print(f"Username: {viewer['login']}")
    print(f"Name: {viewer['name']}")
    print(f"Bio: {viewer['bio']}")


def example_2_parameterized_query():
    """Example 2: Query with variables"""
    print("\n" + "=" * 60)
    print("Example 2: Parameterized Query - Get Repository Info")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    query = """
    query GetRepo($owner: String!, $name: String!) {
        repository(owner: $owner, name: $name) {
            name
            description
            stargazerCount
            forkCount
            isPrivate
            primaryLanguage {
                name
            }
        }
    }
    """
    
    variables = {
        "owner": "microsoft",
        "name": "vscode"
    }
    
    result = client.execute(query, variables)
    repo = result["repository"]
    
    print(f"Repository: {repo['name']}")
    print(f"Description: {repo['description']}")
    print(f"Stars: {repo['stargazerCount']}")
    print(f"Forks: {repo['forkCount']}")
    print(f"Language: {repo['primaryLanguage']['name'] if repo['primaryLanguage'] else 'N/A'}")


def example_3_nested_query():
    """Example 3: Nested query with multiple fields"""
    print("\n" + "=" * 60)
    print("Example 3: Nested Query - Get User and Their Top Repos")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    query = """
    query GetUserRepos($login: String!) {
        user(login: $login) {
            name
            bio
            repositories(first: 3, orderBy: {field: STARS, direction: DESC}) {
                nodes {
                    name
                    stargazerCount
                }
            }
        }
    }
    """
    
    variables = {"login": "torvalds"}
    result = client.execute(query, variables)
    user = result["user"]
    
    print(f"User: {user['name']}")
    print(f"Bio: {user['bio']}")
    print("\nTop repositories by stars:")
    for repo in user['repositories']['nodes']:
        print(f"  - {repo['name']}: ⭐ {repo['stargazerCount']}")


def example_4_error_handling():
    """Example 4: Error handling"""
    print("\n" + "=" * 60)
    print("Example 4: Error Handling")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    # This query has a typo and should fail
    query = """
    {
        viewer {
            invalidField
        }
    }
    """
    
    try:
        result = client.execute(query)
        print("Result:", result)
    except Exception as e:
        print(f"Caught error (as expected): {e}")
        print("\nThis demonstrates proper error handling!")


def example_5_license_usage():
    """Example 5: Finding License Usage Across Multiple GitHub Instances"""
    print("\n" + "=" * 60)
    print("Example 5: License Usage Analysis")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    # Query to get repositories with license information
    license_query = """
    query GetLicenseUsage($login: String!, $first: Int!) {
        user(login: $login) {
            login
            repositories(first: $first, orderBy: {field: UPDATED_AT, direction: DESC}) {
                totalCount
                nodes {
                    name
                    url
                    isPrivate
                    licenseInfo {
                        id
                        name
                        spdxId
                        url
                    }
                    stargazerCount
                    primaryLanguage {
                        name
                    }
                }
            }
        }
    }
    """
    
    # Analyze licenses for multiple users
    users = ["torvalds", "gvanrossum", "sindresorhus"]
    print(f"Analyzing license usage for: {', '.join(users)}\n")
    
    all_licenses = {}
    
    for user in users:
        try:
            variables = {"login": user, "first": 20}
            result = client.execute(license_query, variables)
            user_data = result["user"]
            
            licenses_count = {}
            no_license_count = 0
            
            for repo in user_data["repositories"]["nodes"]:
                license_info = repo.get("licenseInfo")
                if license_info:
                    license_name = license_info.get("name", "Unknown")
                    if license_name not in licenses_count:
                        licenses_count[license_name] = 0
                    licenses_count[license_name] += 1
                else:
                    no_license_count += 1
            
            all_licenses[user] = licenses_count
            
            print(f"📊 {user}:")
            print(f"   Total repos: {len(user_data['repositories']['nodes'])}")
            print(f"   No license: {no_license_count}")
            
            for license_name, count in sorted(licenses_count.items(), key=lambda x: x[1], reverse=True):
                percentage = (count / len(user_data['repositories']['nodes'])) * 100
                print(f"   • {license_name}: {count} ({percentage:.0f}%)")
            
            print()
            
        except Exception as e:
            print(f"Error fetching data for {user}: {e}\n")
    
    # Display cross-instance comparison
    print("=" * 60)
    print("Cross-Instance Comparison")
    print("=" * 60 + "\n")
    
    all_license_names = set()
    for licenses in all_licenses.values():
        all_license_names.update(licenses.keys())
    
    all_license_names = sorted(all_license_names)
    
    print(f"{'License':<25} | {' | '.join(u.ljust(15) for u in users)}")
    print("-" * (27 + len(users) * 17))
    
    for license_name in all_license_names:
        counts = [str(all_licenses[user].get(license_name, 0)).rjust(15) for user in users]
        print(f"{license_name:<25} | {' | '.join(counts)}")


def example_6_enterprise_seat_usage():
    """Example 6: Finding License Seats Across Organization Within Enterprise"""
    print("\n" + "=" * 60)
    print("Example 6: Enterprise Organization Overview")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    # Query to get enterprise organization information
    enterprise_query = """
    query GetEnterpriseOrgSeatUsage($enterpriseSlug: String!, $first: Int!) {
        enterprise(slug: $enterpriseSlug) {
            name
            organizations(first: $first) {
                totalCount
                nodes {
                    id
                    name
                    login
                    url
                    members {
                        totalCount
                    }
                    repositories {
                        totalCount
                    }
                }
                pageInfo {
                    endCursor
                    hasNextPage
                }
            }
        }
    }
    """
    
    # Replace with your actual enterprise slug
    enterprise_slug = "your-enterprise-slug"
    
    try:
        variables = {"enterpriseSlug": enterprise_slug, "first": 50}
        result = client.execute(enterprise_query, variables)
        enterprise = result["enterprise"]
        
        print(f"Enterprise: {enterprise['name']}")
        print(f"Total Organizations: {len(enterprise['organizations']['nodes'])}\n")
        
        # Aggregate statistics
        total_members = 0
        total_repos = 0
        
        print(f"{'Organization':<20} | {'Members':<12} | {'Repositories':<15}")
        print("-" * 60)
        
        for org in enterprise['organizations']['nodes']:
            members = org.get("members", {}).get("totalCount", 0)
            repos = org.get("repositories", {}).get("totalCount", 0)
            
            total_members += members
            total_repos += repos
            
            print(f"{org['name']:<20} | {members:<12} | {repos:<15}")
        
        print("-" * 60)
        print(f"{'TOTAL':<20} | {total_members:<12} | {total_repos:<15}")
        
        print("\n📊 Summary:")
        print(f"  Total members in enterprise: {total_members}")
        print(f"  Total repositories: {total_repos}")
        
    except Exception as e:
        print(f"Note: This requires an enterprise GitHub account with proper permissions.")
        print(f"Error: {e}")
        print(f"\nUsage: Replace '{enterprise_slug}' with your actual enterprise slug")


def example_7_viewer_organizations():
    """Example 7: View Your Organizations (without requiring enterprise)"""
    print("\n" + "=" * 60)
    print("Example 7: Your Organizations (Easier - No Enterprise Required)")
    print("=" * 60 + "\n")
    
    load_dotenv()
    token = os.getenv("GITHUB_TOKEN")
    client = GitHubGraphQLClient(token)
    
    # Query to get authenticated user's organizations
    viewer_orgs_query = """
    query GetViewerOrgSeatUsage {
        viewer {
            login
            organizations(first: 50) {
                totalCount
                nodes {
                    id
                    name
                    login
                    url
                    members {
                        totalCount
                    }
                    repositories {
                        totalCount
                    }
                }
            }
        }
    }
    """
    
    try:
        result = client.execute(viewer_orgs_query)
        viewer = result["viewer"]
        organizations = viewer["organizations"]["nodes"]
        
        print(f"Authenticated as: {viewer['login']}")
        print(f"Member of {len(organizations)} organizations\n")
        
        if not organizations:
            print("You are not a member of any organizations.")
            return
        
        total_members = 0
        total_repos = 0
        
        print(f"{'Organization':<25} | {'Members':<12} | {'Repositories':<15}")
        print("-" * 65)
        
        for org in organizations:
            members = org.get("members", {}).get("totalCount", 0)
            repos = org.get("repositories", {}).get("totalCount", 0)
            
            total_members += members
            total_repos += repos
            
            print(f"{org['name']:<25} | {members:<12} | {repos:<15}")
        
        print("-" * 65)
        print(f"{'TOTAL':<25} | {total_members:<12} | {total_repos:<15}")
        
        print("\n📊 Summary:")
        print(f"  You are a member of {len(organizations)} organization(s)")
        print(f"  Total members across your organizations: {total_members}")
        print(f"  Total repositories: {total_repos}")
        
    except Exception as e:
        print(f"Error fetching organizations: {e}")


def main():
    """Run all examples"""
    print("\n" + "🎓 GitHub GraphQL API Examples")
    
    try:
        example_1_simple_query()
        example_2_parameterized_query()
        example_3_nested_query()
        example_4_error_handling()
        example_5_license_usage()
        example_6_enterprise_seat_usage()
        example_7_viewer_organizations()
        
        print("\n" + "=" * 60)
        print("✓ All examples completed successfully!")
        print("=" * 60 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Examples interrupted by user.")
        print("Goodbye!")
    except Exception as e:
        print(f"\n✗ Error running examples: {e}")
        print("\nMake sure:")
        print("1. You have a .env file with GITHUB_TOKEN set")
        print("2. Your token is valid")
        print("3. You have internet connectivity")


if __name__ == "__main__":
    main()
