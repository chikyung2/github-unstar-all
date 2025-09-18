import requests
import time

def unstar_all_repos(github_token):
    headers = {
        'Authorization': f'token {github_token}',
        'Accept': 'application/vnd.github.v3+json'
    }
    
    # Get list of starred repositories
    starred_url = 'https://api.github.com/user/starred'
    starred_repos = []
    
    page = 1
    while True:
        response = requests.get(f'{starred_url}?page={page}&per_page=100', headers=headers)
        if response.status_code != 200:
            print(f"Error fetching starred repos: {response.status_code}")
            break
            
        repos = response.json()
        if not repos:
            break
            
        starred_repos.extend(repos)
        page += 1
        time.sleep(0.5)  # Rate limiting precaution
    
    # Unstar each repository
    for repo in starred_repos:
        repo_name = repo['full_name']
        unstar_url = f'https://api.github.com/user/starred/{repo_name}'
        
        response = requests.delete(unstar_url, headers=headers)
        if response.status_code == 204:
            print(f"Successfully unstarred {repo_name}")
        else:
            print(f"Failed to unstar {repo_name}: {response.status_code}")
        
        time.sleep(0.5)  # Rate limiting precaution

if __name__ == "__main__":
    # Replace with your GitHub Personal Access Token
    GITHUB_TOKEN = "YOUR_PERSONAL_ACCESS_TOKEN"
    unstar_all_repos(GITHUB_TOKEN)