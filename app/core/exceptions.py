'''
Custom Exception handlers for consistent error responses in the FastAPI application. 
This module defines custom exception classes that can be raised in the application to provide meaningful error messages and HTTP status codes. 
By using these custom exceptions, developers can ensure that error responses are standardized across the application, 
making it easier to handle and debug errors consistently.
'''
from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse # Importing the JSONResponse class from FastAPI to create custom JSON responses for exceptions.


def register_exception_handlers(app: FastAPI): 
    """
    Registers custom exception handlers for the FastAPI application.
    This function takes a FastAPI app instance as an argument and registers custom exception handlers for specific exceptions.
    By registering these handlers, the application can return consistent error responses for known exceptions, improving the user experience and making it easier to debug issues.
    Explicitly mentioned for naming convention. Links to main later. This function registers custom exception handlers for the FastAPI application. 
    #It takes a FastAPI app instance as an argument and registers handlers for specific exceptions, allowing for consistent error responses throughout the application. 
    """
    @app.exception_handler(Exception) # Registering a custom exception handler for the base Exception class. This will catch any unhandled exceptions that occur in the application.
    async def unhandled_exception_handler(request: Request, exc: Exception): # Defining an asynchronous function to handle generic exceptions. It takes the request and the exception as arguments.
        return JSONResponse(
            status_code=500, # Setting the HTTP status code to 500 Internal Server Error for generic exceptions.
            content={"detail": str(exc)}, # Returning a JSON response with a generic error message.
        )
    