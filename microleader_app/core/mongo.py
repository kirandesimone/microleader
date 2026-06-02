"""Synchronous MongoDB client setup and FastAPI dependencies."""

from fastapi import Request
from pymongo import MongoClient
from pymongo.database import Database


def create_mongo_client(uri: str) -> MongoClient:
    """Create a MongoClient and verify the connection with a ping."""
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)

    try:
        client.admin.command("ping")
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        raise Exception(f"Unable to connect to MongoDB: {e}") from e

    return client


def get_db(request: Request) -> Database:
    """FastAPI dependency that returns the active database handle."""
    return request.app.state.db
