
# AI Social Media Caption Generator

A Python-based AI application that generates
creative Instagram captions using Google Gemini API.

## Features

- Generates 3 unique captions.
- Supports multiple writing tones.
- Uses Google Gemini API.
- Secure API key management using .env.
- Handles API and network errors.
- Interactive command-line interface.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project:

   cd First-LLM-API

3. Install dependencies:

   pip install -r requirements.txt

4. Create a .env file:

   GEMINI_API_KEY=your_api_key_here
   GEMINI_MODEL=gemini-2.5-flash

5. Run the application:

   python main.py

## Usage

Enter a topic such as:

- Python Programming
- Artificial Intelligence
- Machine Learning
- Nature Photography

Select your preferred tone and get 3 AI-generated captions.

Type quit to exit.

## Security

Never upload your actual .env file to GitHub.

## Author

Gautam Purohit
