"""
GitHub GraphQL API Client
"""
import requests
from typing import Dict, Any, Optional


class GitHubGraphQLClient:
    """Client for interacting with GitHub's GraphQL API"""
    
    GITHUB_API_URL = "https://api.github.com/graphql"
    
    def __init__(self, token: str):
        """
        Initialize the GitHub GraphQL client.
        
        Args:
            token: GitHub Personal Access Token
        """
        self.token = token
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }
    
    def execute(self, query: str, variables: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Execute a GraphQL query against GitHub API.
        
        Args:
            query: GraphQL query string
            variables: Variables to pass to the query
            
        Returns:
            Response data from GitHub API
            
        Raises:
            Exception: If the query fails
        """
        payload = {
            "query": query
        }
        
        if variables:
            payload["variables"] = variables
        
        try:
            response = requests.post(
                self.GITHUB_API_URL,
                json=payload,
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            
            # Check for GraphQL errors
            if "errors" in data:
                errors = data["errors"]
                error_messages = [error.get("message", "Unknown error") for error in errors]
                raise Exception(f"GraphQL Error: {'; '.join(error_messages)}")
            
            return data.get("data", {})
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error: {str(e)}")
