from dotenv import load_dotenv
load_dotenv()

from langfuse import get_client
langfuse = get_client()

# Verifying connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
