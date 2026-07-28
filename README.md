# Weather Advisory Chatbot

Simple Streamlit chatbot that reads mock weather data from a JSON file and
gives a short advisory (umbrella, hydration, warm clothes, etc.) for each city.

## Files
- `app.py` — the Streamlit app (chat UI + logic)
- `weather_data.json` — mock weather data for 10 Indian cities
- `requirements.txt` — just `streamlit`

## Run it (in VS Code terminal)

```bash
# 1. Go to the project folder
cd weather_chatbot

# 2. (optional but recommended) create a virtual env
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

# 3. Install dependency
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

It will open in your browser at `http://localhost:8501`.

## Try asking
- "How's the weather in Mumbai?"
- "Delhi"
- "What about Shimla today?"

## Extend it later
- Add more cities to `weather_data.json`
- Swap mock data for a real API (e.g. OpenWeatherMap) inside `bot_reply()`
- Add more advisory rules in `get_advisory()`
