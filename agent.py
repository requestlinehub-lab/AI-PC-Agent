import os
import requests
import re
from bs4 import BeautifulSoup

def analyze_repository(repo_url):
      print(f"--- Analyzing {repo_url} ---")
      try:
                response = requests.get(repo_url)
                if response.status_code == 200:
                              soup = BeautifulSoup(response.text, 'html.parser')
                              text_content = soup.get_text()

            # Security patterns to scan for
                    patterns = {
                                  "Google API Key": r'AIza[0-9A-Za-z-_]{35}',
                                  "Stripe API Key": r'sk_live_[0-9a-zA-Z]{24}',
                                  "AWS Access Key": r'AKIA[0-9A-Z]{16}',
                                  "Private Key": r'-----BEGIN[ A-Z]*PRIVATE KEY-----'
                }

                    potential_issues = []
                    for name, pattern in patterns.items():
                                      if re.search(pattern, text_content):
                                                            potential_issues.append(f"Found potential {name}")

                                  if potential_issues:
                                                    return "\n".join(potential_issues)
      else:
                        return "No immediate vulnerabilities detected."
else:
            return f"Failed to access repository. Status: {response.status_code}"
except Exception as e:
          return f"An error occurred: {str(e)}"
  
