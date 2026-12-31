# Weather Forecast Website

A Django-based web application for viewing weather forecasts and conditions. Built with **Python** and **Django**, using environment-based configuration (`.env.example`) for API or app settings.

> **Live Demo:** [Add live URL here, or remove this line if not deployed yet]

## Features

*(Keep only the features present in your code)*

- Search weather by city or location
- Display current weather conditions (e.g., temperature, humidity, wind)
- Multi-day / hourly forecast view
- Clean responsive web interface
- Graceful handling for invalid locations or API errors

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** [e.g., HTML, CSS, JavaScript / Bootstrap]
- **Weather API:** [e.g., OpenWeatherMap / Open-Meteo / WeatherAPI]
- **Configuration:** Environment variables (`.env.example`)

## Project Structure

```text
weather_forecast_website/
|-- weather/           # Django app (views, templates, URLs, etc.)
|-- weatherproject/    # Django project settings & root configuration
|-- .env.example       # Sample environment variables
|-- .gitignore
|-- main.py            # [Describe briefly — e.g., standalone script / entry point]
|-- manage.py          # Django management utility
|-- requirements.txt   # Python dependencies
|-- weather setup      # Setup notes / instructions
`-- README.md
```

## Local Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/karthiksarang/weather_forecast_website.git](https://github.com/karthiksarang/weather_forecast_website.git)
   cd weather_forecast_website
   ```

2. **Create and activate a virtual environment**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Copy `.env.example` to `.env` and fill in the required values (such as your Django secret key and weather API key, if used).

5. **Run migrations (if required) and start the server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
   Open `http://127.0.0.1:8000/` in your browser.

*(Check the `weather setup` file in the repo for any extra project-specific setup steps.)*

## Screenshots

*[Add screenshots of your home page and forecast view here.]*

## Author

**Karthik Sarang** — [GitHub](https://github.com/karthiksarang)

## License

No license file is currently included. Add a `LICENSE` file (for example, MIT) if you plan to allow reuse.
