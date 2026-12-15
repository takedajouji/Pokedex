from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import httpx
import sqlite3
import json
from pathlib import Path

DB_FP = Path(__file__).with_name("pokedex.db")

with sqlite3.connect(DB_FP) as db:
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS pokemon_cache (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE,
            data TEXT NOT NULL,
            fetched_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/pokemon/{pokemon_name}")
async def get_pokemon(pokemon_name: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name.lower()}"
        )
        response.raise_for_status()
        return response.json()
        