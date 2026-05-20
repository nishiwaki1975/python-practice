import requests

def main() -> None:
    """GitHub の公開APIを叩いて、自分のユーザー情報を取得して表示する"""
    # ここを自分のGitHubユーザー名に書き換えて
    username = "nishiwaki1975"
    
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print(f"Name: {data.get('name')}")
        print(f"Public repos: {data.get('public_repos')}")
        print(f"Created at: {data.get('created_at')}")
    else:
        print(f"Error: {response.status_code}")

if __name__ == "__main__":
    main()