# Unstar All GitHub Repos Script

## Overview

This Python script allows you to unstar all repositories you have starred on GitHub using the GitHub API.

## Requirements

- Python 3.x
- `requests` library (`pip install requests`)
- A GitHub Personal Access Token with the `repo` scope

## Setup

1. **Install Dependencies**:
    
    ```bash
    pip install requests
    ```
    
2. **Get a GitHub Personal Access Token**:
    
    - Go to GitHub > Settings > Developer settings > Personal access tokens > Generate new token.
    - Select the `repo` scope.
    - Copy the token and replace `YOUR_PERSONAL_ACCESS_TOKEN` in the script.

## Usage

1. Save the script as `unstar_all_repos.py`.
2. Replace the placeholder token in the script with your GitHub Personal Access Token.
3. Run the script:
    
    ```bash
    python unstar_all_repos.py
    ```
    

## Notes

- The script includes a 0.5-second delay between API calls to avoid hitting GitHub's rate limits.
- Ensure your token is kept secure and never shared publicly.
- Use with caution, as this will unstar all repositories in your account.

## License

MIT License