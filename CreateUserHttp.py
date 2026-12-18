import requests 
from azure.identity import DefaultAzureCredential

def create_user_http():
    # Create a DefaultAzureCredential instance
    credential = DefaultAzureCredential()

    # Get an access token for Microsoft Graph API
    token = credential.get_token("https://graph.microsoft.com/.default").token

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"  
        }
    
    # Define the user properties
    new_user = {
        "accountEnabled": True,
        "displayName": "James Doe",
        "mailNickname": "jamesdoe",
        "userPrincipalName": "jamesdoe@xufu2027jan01hotmail.onmicrosoft.com",
        "passwordProfile": {
            "forceChangePasswordNextSignIn": False,
            "password": "P@ssw0rd123"}    
    }
    
    response = requests.post(
        "https://graph.microsoft.com/v1.0/users",
        headers=headers,
        json=new_user
    )
    
    if response.status_code == 201:
        print(f"User created successfully: {response.json()}")
    elif response.status_code == 400:
        print(f"user may already exist: {response.status_code} - {response.text} ")
    else:
        print(f"Failed to create user: {response.status_code} - {response.text}") 
    

create_user_http()