import pickle
from typing import Optional,List,Dict,Any,Tuple
import numpy as np
import pandas as pd
import os
import httpx
from fastapi import FastAPI,HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()
TMDB_API_KEY=os.getenv("TMDB_API_KEY")

TMDB_BASE="https://api.themoviedb.org/3"
TMDB_IMG_500="https://image.tmdb.org/t/p/w500"

if not TMDB_API_KEY:
    raise RuntimeError("TMDB_API_KEY not found in environment variables")

app=FastAPI(title="Movie Recommender API",version="3.0")

# to access the api from streamlit frontend, we need to allow CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #for stremalit
    allow_methods=["*"],
    allow_headers=["*"],
)
