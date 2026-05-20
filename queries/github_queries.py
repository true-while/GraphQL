# GraphQL queries for GitHub API

USER_PROFILE_QUERY = """
    query GetUserProfile($login: String!) {
        user(login: $login) {
            id
            login
            name
            bio
            email
            location
            createdAt
            followers {
                totalCount
            }
            following {
                totalCount
            }
            repositories(first: 5, orderBy: {field: UPDATED_AT, direction: DESC}) {
                totalCount
            }
        }
    }
"""

REPOSITORIES_QUERY = """
    query GetRepositories($login: String!, $first: Int!) {
        user(login: $login) {
            repositories(first: $first, orderBy: {field: UPDATED_AT, direction: DESC}) {
                nodes {
                    id
                    name
                    description
                    url
                    primaryLanguage {
                        name
                    }
                    stargazerCount
                    forkCount
                    isPrivate
                    updatedAt
                }
                pageInfo {
                    endCursor
                    hasNextPage
                }
            }
        }
    }
"""

PULL_REQUESTS_QUERY = """
    query GetPullRequests($login: String!, $first: Int!) {
        user(login: $login) {
            pullRequests(first: $first, orderBy: {field: UPDATED_AT, direction: DESC}) {
                nodes {
                    id
                    title
                    url
                    state
                    createdAt
                    updatedAt
                    repository {
                        name
                        owner {
                            login
                        }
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

ISSUES_QUERY = """
    query GetIssues($login: String!, $first: Int!) {
        user(login: $login) {
            issues(first: $first, orderBy: {field: UPDATED_AT, direction: DESC}) {
                nodes {
                    id
                    title
                    url
                    state
                    createdAt
                    updatedAt
                    repository {
                        name
                        owner {
                            login
                        }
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

RECENT_COMMITS_QUERY = """
    query GetRecentCommits($login: String!) {
        user(login: $login) {
            repositories(first: 5, orderBy: {field: UPDATED_AT, direction: DESC}) {
                nodes {
                    name
                    defaultBranchRef {
                        target {
                            ... on Commit {
                                history(first: 5) {
                                    nodes {
                                        oid
                                        message
                                        committedDate
                                        author {
                                            name
                                            email
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
"""

LICENSE_USAGE_QUERY = """
    query GetLicenseUsage($login: String!, $first: Int!) {
        user(login: $login) {
            login
            repositories(first: $first, orderBy: {field: UPDATED_AT, direction: DESC}) {
                totalCount
                nodes {
                    id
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
                    forkCount
                    primaryLanguage {
                        name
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

ORG_LICENSE_USAGE_QUERY = """
    query GetOrgLicenseUsage($orgName: String!, $first: Int!) {
        organization(login: $orgName) {
            login
            repositories(first: $first, orderBy: {field: UPDATED_AT, direction: DESC}) {
                totalCount
                nodes {
                    id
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
                    forkCount
                    primaryLanguage {
                        name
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

ENTERPRISE_ORG_SEAT_USAGE_QUERY = """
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

VIEWER_ORG_SEAT_USAGE_QUERY = """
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
