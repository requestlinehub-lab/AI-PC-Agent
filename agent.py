import os
import requests
import re
from bs4 import BeautifulSoup

def analyze_repository(repo_url):
                print(f"--- Analyzing {repo_url} ---")
                try:
                                    response = requests.get(repo_url)
                                    if response.status_code == 200:
                                                            print("Successfully connected. Scanning for patterns...")
                                                            soup = BeautifulSoup(response.text, 'html.parser')

            # Simple vulnerability check: look for hardcoded secrets or common issues
                        text_content = soup.get_text()

            # Placeholder for regex checks
            potential_issues = []
            if re.search(r'AIza[0-9A-Za-z-_]{35}', text_content):
                                        potential_issues.append("Found potential Google API Key.")
                                    if re.search(r'sk_live_[0-9a-zA-Z]{24}', text_content):
                                                                potential_issues.append("Found potential Stripe API Key.")

            if potential_issues:
                                        print("Issues found:")
                                        for issue in potential_issues:
                                                                        print(f"- {issue}")
            else:
                print("No immediate vulnerabilities detected.")
else:
            print(f"Failed to access repository. Status: {response.status_code}")
except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
                print("AI Coding Agent Dashboard Initialized")
    url = input("Enter the GitHub repository URL to scan: ")
    if url.startswith("http"):
                        analyze_repository(url)
else:
        print("Invalid URL format.")
