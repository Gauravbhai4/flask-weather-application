# Flask Weather Application

This is a simple Flask web application that allows users to get weather information for different cities. Users can sign up, log in, and add or remove cities from their list.

## Features

- User authentication (signup, login, logout)
- Add and remove cities
- Display weather information for added cities
- Responsive design using Bootstrap

## Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/your-username/flask-weather-application.git
   cd flask-weather-application
   ```

2. **Create a virtual environment and activate it:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. **Install the dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. **Create a `.env` file** in the root directory of the project.

2. **Add your OpenWeatherMap API key** to the `.env` file:

   ```
   OPENWEATHERMAP_API_KEY="your_api_key_here"
   ```

   You can get a free API key from [OpenWeatherMap](https://openweathermap.org/api).

## Usage

1. **Run the application:**

   ```bash
   flask run
   ```

2. **Open your web browser** and go to `http://127.0.0.1:5000`.

## Database

The application uses SQLite as its database. The database file `weather.db` will be created automatically when you run the application for the first time.

To initialize the database manually, you can run the following command:

```bash
python -c "from database import init_db; init_db()"
```