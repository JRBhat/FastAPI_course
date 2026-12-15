'''
Handles JWT token creation and verification logic for authentication.
'''

from datetime import datetime, timezone, timedelta
from jose import jwt, JWTError # Importing the jwt and JWTError classes from the jose library for handling JWT tokens and errors.
from app.core.congig import settings # Importing the settings object from the config module to access app-wide settings like JWT secret key and algorithm. Note: __init__.py allows importing from the config module without specifying the file name.


# Function to create a JWT token with the provided data and expiration time. This token is needed for authentication and authorization in the application. Without this token, users will not be able to access the protected endpoints of the application.
def create_token(data: dict, expire_minutes: 30): # expire_minutes is an optional parameter that specifies the expiration time for the token in minutes. Default value is 30 minutes. Needed because JWT tokens have a limited lifespan for security reasons, and this parameter allows the caller to specify how long the token should be valid for.
    to_encode = data.copy() # Create a copy of the input data dictionary to avoid modifying the original data.
    expire = datetime.now(timezone.utc) + timedelta(minutes=expire_minutes) # Calculate the expiration time for the token by adding the specified number of minutes to the current UTC time.
    to_encode.update({"exp": expire}) # Add the expiration time to the data dictionary under the key "
    return jwt.encode(to_encode,
                        settings.JWT_SECRET_KEY, 
                        algorithm=settings.JWT_ALGORITHM
                    ) # Returns the encoded JWT token. Encoding contains the data, expiration time, secret key, and algorithm used for signing the token. This token can be sent to clients for authentication and authorization purposes.


def verify_token(token: str): 
    ''' 
    Verifies the provided JWT token and returns the decoded payload if the token is valid. 
    If the token is invalid or expired, it returns None. This function is used to authenticate users and authorize access to protected endpoints in the application. 
    Without this verification, users will not be able to access the protected resources of the application.
    '''


    try:
        # Decode the token using the secret key and algorithm specified in the settings. If the token is invalid or expired, this will raise a JWTError.
        payload = jwt.decode(token, 
                             settings.JWT_SECRET_KEY, 
                             algorithms=[settings.JWT_ALGORITHM]
                            ) 
        return payload # Return the decoded payload if the token is valid.
    
    except JWTError: # Catch any JWTError exceptions that occur during decoding.
        return None # Return None if the token is invalid or expired. This can be handled by the caller to provide appropriate feedback to the user.

    