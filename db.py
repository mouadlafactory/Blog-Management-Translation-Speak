"""
Database Connection Module for Blog Management System
This file handles the connection to PostgreSQL database.
"""

import psycopg2
from psycopg2 import Error
from dotenv import load_dotenv
import os

load_dotenv()


def get_connection():
    """
    Creates and returns a connection to the PostgreSQL database.
    
    Returns:
        connection: A psycopg2 connection object, or None if connection fails
    
    Note: In production, use environment variables for credentials!
    """
    try:
        connection = psycopg2.connect(
            host=os.getenv("HOST"),
            database=os.getenv("DATABASE"),
            user=os.getenv("USER_NAME"),
            password=os.getenv("PASSWORD")
        )
        return connection
    except Error as e:
        print(f"Error connecting to PostgreSQL database: {e}")
        return None


def close_connection(connection):
    """
    Closes the database connection safely.
    
    Args:
        connection: The psycopg2 connection object to close
    """
    if connection:
        connection.close()

