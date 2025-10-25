# 🎬 Movie Recommendation System

A web-based movie recommendation system that suggests new movies based on user ratings using collaborative filtering and content-based approaches.

## 🏗️ Project Structure

```
Movie_Rec/
├── backend/                 # FastAPI recommendation API
│   ├── main.py            # Main API server
│   └── requirements.txt   # Python dependencies
├── frontend/              # Streamlit web application
│   ├── app.py            # Main Streamlit app
│   └── requirements.txt  # Python dependencies
├── data/                  # MovieLens dataset storage
└── README.md             # This file
```

## 🚀 Features

- **Movie Rating System**: Rate movies you've seen (1-5 stars)
- **Personalized Recommendations**: AI-powered movie suggestions
- **Movie Database**: Browse and search through available movies
- **User Management**: Track ratings and preferences per user
- **Modern Web Interface**: Clean, responsive Streamlit UI

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the FastAPI server:
   ```bash
   python main.py
   ```
   
   The API will be available at: http://localhost:8000
   
   API documentation: http://localhost:8000/docs

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
   
   The web app will open at: http://localhost:8501

## 📊 Data Setup

### MovieLens Dataset
The system is designed to work with the MovieLens dataset. To use real data:

1. Download the MovieLens dataset from: https://grouplens.org/datasets/movielens/
2. Extract the files to the `data/` directory
3. Update the backend code to load the actual dataset instead of sample data

### Sample Data Structure
```json
{
  "movies": [
    {
      "id": 1,
      "title": "Toy Story",
      "genre": "Animation",
      "year": 1995
    }
  ],
  "ratings": [
    {
      "user_id": 1,
      "movie_id": 1,
      "rating": 4.5,
      "timestamp": "1995-01-01"
    }
  ]
}
```

## 🔧 API Endpoints

- `GET /` - Root endpoint
- `GET /movies` - Get all movies
- `GET /movies/{movie_id}` - Get specific movie
- `POST /recommendations` - Get personalized recommendations
- `GET /health` - Health check

## 🎯 Usage

1. **Start the Backend**: Run the FastAPI server first
2. **Start the Frontend**: Run the Streamlit app
3. **Rate Movies**: Use the "Rate Movies" page to rate films you've seen
4. **Get Recommendations**: Use the "Get Recommendations" page to receive suggestions
5. **Browse Movies**: Explore the movie database

## 🔮 Future Enhancements

- [ ] Database integration (PostgreSQL/MySQL)
- [ ] Advanced ML algorithms (neural networks, matrix factorization)
- [ ] User authentication and profiles
- [ ] Movie posters and additional metadata
- [ ] Social features (friend recommendations, reviews)
- [ ] Mobile-responsive design
- [ ] Real-time recommendations

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**: If port 8000 or 8501 is busy, change the port in the respective files
2. **Dependencies Issues**: Make sure you're using the correct Python version and virtual environment
3. **API Connection Error**: Ensure the backend is running before starting the frontend

### Getting Help

- Check the API documentation at http://localhost:8000/docs
- Review the console output for error messages
- Ensure all dependencies are properly installed

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Happy movie watching! 🍿**
