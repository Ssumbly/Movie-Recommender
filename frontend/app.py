import streamlit as st
import requests
import json
from typing import List, Dict, Any
import re

# Page configuration with modern styling
st.set_page_config(
    page_title="MovieAI",
    page_icon="��",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern minimalist design
st.markdown("""
<style>
    /* Modern color scheme and typography */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #ffffff;
    }
    
    /* Custom header styling */
    .main-header {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Modern card styling */
    .movie-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .movie-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }
    
    /* Modern input styling */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid rgba(255, 255, 255, 0.3);
        background: rgba(255, 255, 255, 0.9);
        color: #333;
        font-size: 16px;
        padding: 12px 16px;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Modern button styling */
    .stButton > button {
        border-radius: 12px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        color: white;
        font-weight: 600;
        padding: 12px 24px;
        font-size: 16px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
    }
    
    /* Modern sidebar styling */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Custom metrics styling */
    .metric-container {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Constants
API_BASE_URL = "http://localhost:8000"
TMDB_API_KEY = st.secrets.get("TMDB_API_KEY", "")
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

def main():
    """Main Streamlit application with modern design"""
    
    # Modern header with gradient background
    st.markdown("""
    <div class="main-header">
        <h1 style="text-align: center; margin: 0; font-size: 3rem; font-weight: 300; color: white;">
            �� MovieAI
        </h1>
        <p style="text-align: center; margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9; font-weight: 300;">
            Discover your next favorite movie with AI-powered recommendations
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Connection test with modern styling
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔌 Test Connection", use_container_width=True):
            test_backend_connection()
    
    # Main recommendation interface
    show_recommendation_interface()

def test_backend_connection():
    """Test connection to the FastAPI backend with modern styling"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            st.success("✅ Backend connected successfully!")
        else:
            st.error(f"❌ Backend error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend")
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")

def show_recommendation_interface():
    """Modern recommendation interface"""
    
    # Create a modern card container
    st.markdown("""
    <div style="background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(10px); 
                border-radius: 20px; padding: 2rem; margin: 2rem 0; 
                border: 1px solid rgba(255, 255, 255, 0.2);">
        <h2 style="text-align: center; margin: 0 0 1.5rem 0; color: white; font-weight: 300;">
            🎯 Get Personalized Recommendations
        </h2>
        <p style="text-align: center; margin: 0 0 2rem 0; color: rgba(255, 255, 255, 0.8); font-size: 1.1rem;">
            Enter movies you love and let our AI find similar ones for you
        </p>
    """, unsafe_allow_html=True)
    
    # Modern input section
    st.markdown("### 📝 Your Favorite Movies")
    
    # Create elegant input fields
    movie_inputs = []
    input_cols = st.columns(3)
    
    placeholders = ["Forrest Gump (1994)", "Inglourious Basterds (2009)", "Heat (1995)"]
    
    for i, col in enumerate(input_cols):
        with col:
            movie = st.text_input(
                f"Movie {i+1}",
                placeholder=placeholders[i],
                key=f"movie_{i}",
                help=f"Enter the title of movie {i+1} you enjoy"
            )
            if movie.strip():
                movie_inputs.append(movie.strip())
    
    # Modern recommendation button
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Get AI Recommendations", type="primary", use_container_width=True, disabled=len(movie_inputs) < 2):
            if len(movie_inputs) < 2:
                st.warning("Please enter at least 2 movies to get recommendations.")
            else:
                get_recommendations(movie_inputs)
    
    st.markdown("</div>", unsafe_allow_html=True)

def get_recommendations(movie_titles: List[str]):
    """Get movie recommendations with modern styling"""
    
    # Modern loading section
    with st.spinner("🤖 AI is analyzing your movie preferences..."):
        try:
            payload = {"movies": movie_titles}
            response = requests.post(f"{API_BASE_URL}/recommend", json=payload, timeout=30)
            
            if response.status_code == 200:
                results = response.json()
                display_recommendations(results)
            else:
                st.error(f"❌ API Error: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to backend")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

def display_recommendations(results: Dict[str, Any]):
    """Display recommendations with modern card design"""
    
    # Input movies display
    st.markdown("""
    <div style="background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(10px); 
                border-radius: 16px; padding: 1.5rem; margin: 1rem 0; 
                border: 1px solid rgba(255, 255, 255, 0.2);">
        <h3 style="margin: 0 0 1rem 0; color: white;">🎯 Based on your selections</h3>
        <p style="margin: 0; color: rgba(255, 255, 255, 0.9); font-size: 1.1rem;">
            {input_movies}
        </p>
    </div>
    """.format(input_movies=", ".join(results['input_movies'])), unsafe_allow_html=True)
    
    # Algorithm info with modern metrics
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="metric-container">
            <h4 style="margin: 0 0 0.5rem 0; color: white;">🧠 Algorithm</h4>
            <p style="margin: 0; color: rgba(255, 255, 255, 0.8);">{algorithm}</p>
        </div>
        """.format(algorithm=results['algorithm']), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-container">
            <h4 style="margin: 0 0 0.5rem 0; color: white;">🔍 Features Used</h4>
            <p style="margin: 0; color: rgba(255, 255, 255, 0.8);">{features}</p>
        </div>
        """.format(features=results['features_used']), unsafe_allow_html=True)
    
    # Recommendations section
    st.markdown(f"""
    <h3 style="margin: 2rem 0 1rem 0; color: white; text-align: center;">
        🎬 Top {results['total_recommendations']} Recommendations
    </h3>
    """, unsafe_allow_html=True)
    
    if not results['recommendations']:
        st.warning("No recommendations found. Try different movies!")
        return
    
    # Display recommendations in modern cards
    for i, movie in enumerate(results['recommendations'], 1):
        display_movie_card(movie, i)

def display_movie_card(movie: Dict[str, Any], rank: int):
    """Display a single movie recommendation in a modern card"""
    
    # Get movie poster
    poster_url = get_movie_poster(movie['title'])
    
    # Create modern card layout
    col1, col2 = st.columns([1, 3])
    
    with col1:
        if poster_url:
            st.image(poster_url, width=150, use_column_width=True)
        else:
            # Placeholder for missing poster
            st.markdown("""
            <div style="width: 150px; height: 225px; background: rgba(255, 255, 255, 0.1); 
                        border-radius: 12px; display: flex; align-items: center; justify-content: center; 
                        border: 2px dashed rgba(255, 255, 255, 0.3);">
                <span style="color: rgba(255, 255, 255, 0.5); font-size: 3rem;">��</span>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="movie-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
                <h3 style="margin: 0; color: #333; font-weight: 600;">#{rank} {movie['title']}</h3>
                <span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                            color: white; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem; font-weight: 600;">
                    {int(movie['similarity_score'] * 100)}% Match
                </span>
            </div>
            
            <p style="margin: 0.5rem 0; color: #666; font-size: 1rem;">
                <strong>�� Genres:</strong> {movie['genres']}
            </p>
            
            <p style="margin: 0.5rem 0; color: #666; font-size: 1rem;">
                <strong>🆔 ID:</strong> {movie['movie_id']}
            </p>
            
            <div style="margin: 1rem 0;">
                <p style="margin: 0 0 0.5rem 0; color: #666; font-size: 0.9rem;">
                    Similarity Score: {movie['similarity_score']:.3f}
                </p>
                <div style="background: #f0f0f0; border-radius: 10px; height: 8px; overflow: hidden;">
                    <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); 
                                height: 100%; width: {movie['similarity_score'] * 100}%; border-radius: 10px;">
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def get_movie_poster(movie_title: str) -> str:
    """Get movie poster from TMDB API"""
    if not TMDB_API_KEY:
        return ""
    
    try:
        clean_title = re.sub(r'\(\d{4}\)', '', movie_title).strip()
        search_url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            'api_key': TMDB_API_KEY,
            'query': clean_title,
            'language': 'en-US',
            'page': 1
        }
        
        response = requests.get(search_url, params=params, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data['results']:
                movie = data['results'][0]
                poster_path = movie.get('poster_path')
                if poster_path:
                    return f"{TMDB_IMAGE_BASE_URL}{poster_path}"
        
        return ""
        
    except Exception:
        return ""

def show_sidebar_info():
    """Modern sidebar with app information"""
    st.sidebar.markdown("""
    <div style="background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(10px); 
                border-radius: 16px; padding: 1.5rem; margin: 1rem 0; 
                border: 1px solid rgba(255, 255, 255, 0.2);">
        <h3 style="margin: 0 0 1rem 0; color: white;">ℹ️ About MovieAI</h3>
        <p style="margin: 0.5rem 0; color: rgba(255, 255, 255, 0.8); font-size: 0.9rem;">
            This app uses advanced AI to analyze movie content and find similar films based on genres, themes, and characteristics.
        </p>
        <p style="margin: 0.5rem 0; color: rgba(255, 255, 255, 0.8); font-size: 0.9rem;">
            <strong>Technology:</strong><br>
            • TF-IDF Vectorization<br>
            • Cosine Similarity<br>
            • Content-based Filtering
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # API status
    st.sidebar.markdown("""
    <div style="background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(10px); 
                border-radius: 16px; padding: 1.5rem; margin: 1rem 0; 
                border: 1px solid rgba(255, 255, 255, 0.2);">
        <h4 style="margin: 0 0 1rem 0; color: white;">🔌 System Status</h4>
    """, unsafe_allow_html=True)
    
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=2)
        if response.status_code == 200:
            st.sidebar.success("✅ Backend Online")
        else:
            st.sidebar.error("❌ Backend Error")
    except:
        st.sidebar.error("❌ Backend Offline")
    
    st.sidebar.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    # Show modern sidebar
    show_sidebar_info()
    
    # Run main app
    main()