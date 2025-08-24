# Agentic Mini - Simple AI Assistant with Tools

A lightweight AI assistant that can fetch weather information and news headlines using OpenAI's GPT model and external APIs.

## Features

- Get real-time weather information for any city
- Fetch top 3 news headlines about any topic
- Natural language interface powered by GPT-4
- Easy to extend with new tools

## Prerequisites

- Python 3.x
- OpenAI API key
- WeatherAPI key
- NewsAPI key

## Installation

1. Clone the repository
2. Install the required dependencies:

```sh
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory with your API keys:

```sh
OPENAI_API_KEY=your_openai_api_key
WEATHER_API_KEY=your_weather_api_key
NEWS_API_KEY=your_news_api_key
```

## Usage

Run the agent:

```sh
python agent.py
```

You can then interact with the assistant by typing queries. For example:

- "What's the weather in London?"
- "Show me news about artificial intelligence"
- "What's the temperature in Tokyo?"

Type 'exit' to quit the program.

## Project Structure

- `agent.py` - Main agent implementation with OpenAI integration
- `tools.py` - Implementation of weather and news tools
- `requirements.txt` - Python dependencies
- `.env` - API key configuration

## How It Works

1. The agent receives a user query
2. It uses GPT-4 to determine whether to:
   - Answer directly
   - Use the weather tool
   - Use the news tool
3. If a tool is needed, it executes the appropriate function
4. Returns the result to the user

## Tools Available

### Weather Tool
- Function: `get_weather(city)`
- Returns current temperature and weather conditions
- Uses WeatherAPI.com

### News Tool
- Function: `get_news(topic)`
- Returns top 3 headlines about the specified topic
- Uses NewsAPI.org

## Environment Variables

- `OPENAI_API_KEY` - Your OpenAI API key
- `WEATHER_API_KEY` - Your WeatherAPI.com API key
- `NEWS_API_KEY` - Your NewsAPI.org API key
