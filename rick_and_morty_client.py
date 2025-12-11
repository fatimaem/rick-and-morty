"""
Rick and Morty GraphQL API Client Module.

Provides async access to the Rick and Morty GraphQL API for fetching
characters, locations, and episodes.
"""

from __future__ import annotations

from types import TracebackType

import httpx

__all__ = ["RickAndMortyClient"]

API_URL = "https://rickandmortyapi.com/graphql"


class RickAndMortyClient:
    """Async client for the Rick and Morty GraphQL API."""

    def __init__(self) -> None:
        self._client = httpx.AsyncClient()

    async def __aenter__(self) -> "RickAndMortyClient":
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        await self._client.aclose()

    async def _execute(self, query: str) -> dict:
        """Execute a GraphQL query and return the response data."""
        response = await self._client.post(API_URL, json={"query": query})
        response.raise_for_status()
        return response.json()["data"]

    async def get_all_characters(self) -> list[dict]:
        """Fetch all characters from the API."""
        query = """
        query {
            characters {
                results {
                    id
                    name
                    status
                    species
                    gender
                    origin { name }
                    location { name }
                    image
                }
            }
        }
        """
        data = await self._execute(query)
        return data["characters"]["results"]

    async def get_all_locations(self) -> list[dict]:
        """Fetch all locations from the API."""
        query = """
        query {
            locations {
                results {
                    id
                    name
                    type
                    dimension
                }
            }
        }
        """
        data = await self._execute(query)
        return data["locations"]["results"]

    async def get_all_episodes(self) -> list[dict]:
        """Fetch all episodes from the API."""
        query = """
        query {
            episodes {
                results {
                    id
                    name
                    air_date
                    episode
                }
            }
        }
        """
        data = await self._execute(query)
        return data["episodes"]["results"]

