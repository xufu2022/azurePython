from msgraph import GraphServiceClient
from azure.identity import DefaultAzureCredential
import asyncio
from msgraph.generated.models.user import User
from msgraph.generated.models.password_profile import  PasswordProfile



async def create_user():
    # Create a GraphServiceClient instance with DefaultAzureCredential
    credential = DefaultAzureCredential()
    client = GraphServiceClient(credential)

    password_profile = PasswordProfile(
        password="P@ssw0rd123",
        force_change_password_next_sign_in=False)


    # Define the user properties
    new_user = User(
        account_enabled=True,
        display_name="James Doe",
        mail_nickname="jamesdoe",
        user_principal_name="jamesdoe@xufu2027jan01hotmail.onmicrosoft.com",
        password_profile=password_profile
    )

    response = await client.users.post(body=new_user)
    print(f"User created with ID: {response.id}")   
    
asyncio.run(create_user())