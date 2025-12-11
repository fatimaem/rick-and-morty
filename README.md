# Rick and Morty GraphQL Client

A minimal, async Python client for the [Rick and Morty GraphQL API](https://rickandmortyapi.com/graphql).

## Project Structure

```
├── rick_and_morty_client.py   # Async GraphQL client module
├── app.py                      # Sample application
├── requirements.txt            # Dependencies
└── README.md                   # This file
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the sample application:

```bash
python app.py
```

This will fetch all characters, locations, and episodes from the API and save them to JSON files.

## Output

After running the script, you will have:

- `characters.json` — All characters with id, name, status, species, gender, origin, location, and image
- `locations.json` — All locations with id, name, type, and dimension
- `episodes.json` — All episodes with id, name, air_date, and episode code

## Using the Client Module

```python
import asyncio
from rick_and_morty_client import RickAndMortyClient

async def main():
    async with RickAndMortyClient() as client:
        characters = await client.get_all_characters()
        locations = await client.get_all_locations()
        episodes = await client.get_all_episodes()
        
        print(f"Found {len(characters)} characters")
        print(f"Found {len(locations)} locations")
        print(f"Found {len(episodes)} episodes")

asyncio.run(main())
```

