"""
Sample application demonstrating the Rick and Morty GraphQL client.

Fetches all characters, locations, and episodes from the API
and saves each dataset to a separate JSON file.
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path

from rick_and_morty_client import RickAndMortyClient


def save_json(data: list[dict], filename: str) -> None:
    """Save data to a JSON file."""
    Path(filename).write_text(json.dumps(data, indent=2, ensure_ascii=False))


async def main() -> None:
    """Fetch data from Rick and Morty API and save to JSON files."""
    async with RickAndMortyClient() as client:
        characters, locations, episodes = await asyncio.gather(
            client.get_all_characters(),
            client.get_all_locations(),
            client.get_all_episodes(),
        )

    save_json(characters, "characters.json")
    save_json(locations, "locations.json")
    save_json(episodes, "episodes.json")

    print(f"✓ Saved {len(characters)} characters to characters.json")
    print(f"✓ Saved {len(locations)} locations to locations.json")
    print(f"✓ Saved {len(episodes)} episodes to episodes.json")


if __name__ == "__main__":
    asyncio.run(main())

