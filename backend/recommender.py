import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
import os
from typing import List, Dict, Tuple

class MovieRecommender:
    def __init__(self, data_dir: str = "../data/ml-latest"):
        """
        Initialize the movie recommender system.
        
        Args:
            data_dir: Directory containing MovieLens CSV files
        """
        self.data_dir = data_dir
        self.movies_df = None
        self.tfidf_matrix = None
        self.tfidf_vectorizer = None
        self.movie_indices = None
        
    def load_data(self) -> bool:
        """
        Load MovieLens dataset from CSV files.
        
        Returns:
            bool: True if data loaded successfully, False otherwise
        """
        try:
            # Try to load the actual MovieLens dataset
            movies_path = os.path.join(self.data_dir, "movies.csv")
            if os.path.exists(movies_path):
                print(f"Loading MovieLens dataset from: {movies_path}")
                self.movies_df = pd.read_csv(movies_path)
                
                # Check the structure of the loaded data
                print(f"Dataset columns: {list(self.movies_df.columns)}")
                print(f"First few movies:")
                print(self.movies_df.head())
                
                print(f"Loaded {len(self.movies_df)} movies from MovieLens dataset")
                return True
            else:
                print(f"MovieLens dataset not found at: {movies_path}")
                print("Available files in data directory:")
                if os.path.exists(os.path.dirname(self.data_dir)):
                    for file in os.listdir(os.path.dirname(self.data_dir)):
                        print(f"  - {file}")
                return False
            
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def preprocess_data(self):
        """Preprocess the movie data for TF-IDF vectorization."""
        if self.movies_df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        # Clean and prepare text data
        self.movies_df['genres_clean'] = self.movies_df['genres'].fillna('')
        
        # Create a combined text field for TF-IDF (genres + title)
        self.movies_df['combined_features'] = (
            self.movies_df['genres_clean'] + ' ' + 
            self.movies_df['title'].str.replace(r'\(\d{4}\)', '', regex=True).str.strip()
        )
        
        # Create movie index mapping
        self.movie_indices = pd.Series(self.movies_df.index, index=self.movies_df['title'])
    
    def create_tfidf_matrix(self, max_features: int = 1000):
        """
        Create TF-IDF matrix from movie genres and titles.
        
        Args:
            max_features: Maximum number of features for TF-IDF vectorizer
        """
        if self.movies_df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        # Initialize TF-IDF vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=max_features,
            stop_words='english',
            ngram_range=(1, 2),  # Use unigrams and bigrams
            min_df=1,
            max_df=0.95
        )
        
        # Fit and transform the combined features
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(
            self.movies_df['combined_features']
        )
        
        print(f"Created TF-IDF matrix with shape: {self.tfidf_matrix.shape}")
    
    def find_similar_movies(self, movie_titles: List[str], top_n: int = 10) -> List[Dict]:
        """
        Find similar movies based on input movie titles.
        
        Args:
            movie_titles: List of movie titles to find similar movies for
            top_n: Number of similar movies to return
            
        Returns:
            List of dictionaries containing similar movie information
        """
        if self.tfidf_matrix is None:
            raise ValueError("TF-IDF matrix not created. Call create_tfidf_matrix() first.")
        
        if not movie_titles:
            return []
        
        # Get indices for input movies
        input_indices = []
        for title in movie_titles:
            if title in self.movie_indices:
                input_indices.append(self.movie_indices[title])
            else:
                print(f"Warning: Movie '{title}' not found in dataset")
        
        if not input_indices:
            return []
        
        # Calculate average TF-IDF vector for input movies
        input_vectors = self.tfidf_matrix[input_indices]
        avg_input_vector = np.mean(input_vectors.toarray(), axis=0).reshape(1, -1)
        
        # Calculate cosine similarity with all movies
        similarities = cosine_similarity(avg_input_vector, self.tfidf_matrix).flatten()
        
        # Get top similar movies (excluding input movies)
        similar_indices = similarities.argsort()[-top_n-len(input_indices):][::-1]
        
        # Filter out input movies and get top_n results
        similar_movies = []
        count = 0
        for idx in similar_indices:
            if idx not in input_indices and count < top_n:
                movie_info = self.movies_df.iloc[idx]
                similar_movies.append({
                    'title': movie_info['title'],
                    'genres': movie_info['genres'],
                    'similarity_score': float(similarities[idx]),
                    'movie_id': int(movie_info['movieId'])
                })
                count += 1
        
        return similar_movies
    
    def get_movie_recommendations(self, movie_titles: List[str], top_n: int = 10) -> Dict:
        """
        Get movie recommendations for given movie titles.
        
        Args:
            movie_titles: List of movie titles
            top_n: Number of recommendations to return
            
        Returns:
            Dictionary containing recommendations and metadata
        """
        try:
            # Load data if not already loaded
            if self.movies_df is None:
                self.load_data()
            
            # Preprocess data
            self.preprocess_data()
            
            # Create TF-IDF matrix
            self.create_tfidf_matrix()
            
            # Find similar movies
            similar_movies = self.find_similar_movies(movie_titles, top_n)
            
            return {
                'input_movies': movie_titles,
                'recommendations': similar_movies,
                'total_recommendations': len(similar_movies),
                'algorithm': 'TF-IDF + Cosine Similarity',
                'features_used': 'Genres + Movie Titles'
            }
            
        except Exception as e:
            return {
                'error': str(e),
                'input_movies': movie_titles
            }

# Example usage and testing
if __name__ == "__main__":
    # Initialize recommender
    recommender = MovieRecommender()
    
    # Test with sample movies
    test_movies = ["Toy Story (1995)", "Jumanji (1995)"]
    
    print("Testing Movie Recommender System...")
    print("=" * 50)
    
    # Get recommendations
    results = recommender.get_movie_recommendations(test_movies, top_n=5)
    
    if 'error' not in results:
        print(f"Input movies: {results['input_movies']}")
        print(f"Algorithm: {results['algorithm']}")
        print(f"Features used: {results['features_used']}")
        print(f"\nTop {results['total_recommendations']} similar movies:")
        print("-" * 50)
        
        for i, movie in enumerate(results['recommendations'], 1):
            print(f"{i}. {movie['title']}")
            print(f"   Genres: {movie['genres']}")
            print(f"   Similarity Score: {movie['similarity_score']:.4f}")
            print()
    else:
        print(f"Error: {results['error']}")