'''
Defines the login route for the FastAPI application using the JWT authentication mechanism. 
This route handles user login requests, verifies user credentials, and generates JWT tokens for authenticated users. 
The generated tokens are used for subsequent requests to access protected endpoints in the application.
'''

from fastapi import APIRouter
from pydantic import BaseModel
from app.core.security import create_token


router = APIRouter() # Creating an instance of the APIRouter class to define the login route. This allows for modular route definitions in the FastAPI application.

class AuthInput(BaseModel): # Defining a Pydantic model for the input data of the login route. This model specifies the expected structure of the request body.Expects the user to provide a username and password in the request body when making a login request.
    username: str # The username field is expected to be a string.
    password: str # The password field is expected to be a string.

@router.post("/login") # Defining a POST route for the login endpoint. This route will handle login requests from clients.
async def login(auth: AuthInput): # Defining an asynchronous function to handle login requests
    """
    Handles user login requests, verifies credentials, and generates JWT tokens for authenticated users.
    Expects a JSON payload with 'username' and 'password' fields in the request body.
    Returns a JSON response containing the generated JWT token if authentication is successful.
    """
    # For demonstration purposes, we are using hardcoded credentials. In a real application, you would verify the credentials against a database or other secure storage.
    if (auth.username == "admin") and (auth.password == "admin"): # Checking if the provided username and password match the hardcoded credentials.
        token = create_token({"sub": auth.username}) # Calling the create_token function to generate a JWT token using the provided token data.
        return {"access_token": token} # Returning a JSON response containing the generated JWT token. The client can use this token for subsequent requests to access protected endpoints.
    else:
        return {"error": "Invalid Credentials"} # Returning an error message if the provided credentials are invalid.