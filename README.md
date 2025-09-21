# Weather API with FastAPI 🌦️

A simple Weather API built with FastAPI that fetches real-time weather data from the OpenWeatherMap API.

## Features
- Fetch current weather by city name
- Returns temperature, humidity, wind, cloudiness
- Converts sunrise and sunset times into human-readable format
- Clean and frontend-ready JSON response

## Installation

1. Clone the repository
   ```bash
   git clone https://github.com/your-username/weather-api.git
   cd weather-api 
   ```

2. Start a virtual environment 
   ```
   Python -m venv venv
   source venv/bin/activate   # Linux / Termux
   venv\Scripts\activate      # Windows
   ```

3. Install requirements
   ```python
   pip install -r requirements.txt
   ```
   - Start a redis server locally
   ```
   redis-server
   ```
   - Ensure you have redis installed in your command prompt

4. Get OpenWeatherMap API key and create a place the code below inside a .env file 
   ```
   WEATHER_API_KEY=your_openweathermap_api_key
   ```

5. run the file 
   ```
   python main.py
   ```
