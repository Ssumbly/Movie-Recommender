from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uvicorn
from recommender import MovieRecommender

# Initialize FastAPI app
app = FastAPI(
    title="Movie Recommendation API",
    description="API for movie recommendations using TF-IDF and cosine similarity",
    version="1.0.0"
)

# Data models
class MovieRecommendationRequest(BaseModel):
    movies: List[str]

class MovieRecommendationResponse(BaseModel):
    input_movies: List[str]
    recommendations: List[dict]
    total_recommendations: int
    algorithm: str
    features_used: str

# Initialize the movie recommender with correct data path
try:
    movie_recommender = MovieRecommender("../data/ml-latest")
    print("✅ MovieRecommender initialized successfully")
except Exception as e:
    print(f"❌ Error initializing MovieRecommender: {e}")
    movie_recommender = None

# API endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Movie Recommendation API is running!"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

@app.post("/recommend", response_model=MovieRecommendationResponse)
async def recommend_movies(request: MovieRecommendationRequest):
    """
    Get movie recommendations based on input movie titles using TF-IDF and cosine similarity.
    
    Args:
        request: JSON payload containing list of movie titles
        
    Returns:
        JSON response with recommended movies and metadata
    """
    try:
        if not request.movies:
            raise HTTPException(status_code=400, detail="Movie list cannot be empty")
        
        if movie_recommender is None:
            raise HTTPException(status_code=500, detail="MovieRecommender not initialized")
        
        # Get recommendations using the recommender system
        results = movie_recommender.get_movie_recommendations(request.movies, top_n=10)
        
        if 'error' in results:
            raise HTTPException(status_code=500, detail=f"Recommendation error: {results['error']}")
        
        return MovieRecommendationResponse(
            input_movies=results['input_movies'],
            recommendations=results['recommendations'],
            total_recommendations=results['total_recommendations'],
            algorithm=results['algorithm'],
            features_used=results['features_used']
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

# Main entry point
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)