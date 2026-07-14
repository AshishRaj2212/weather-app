# 🌦️ Weather App using OpenWeather API

A simple Python application that fetches **real-time weather information** for any city using the **OpenWeather API**.

This project demonstrates REST API integration, JSON parsing, secure API key management using environment variables, and exception handling in Python.

---

## 📌 Features

- 🌍 Search weather by city name
- 🌡️ Current temperature (°C)
- 🤗 Feels Like temperature
- 💧 Humidity
- 💨 Wind Speed
- 📈 Atmospheric Pressure
- ☁️ Weather Description
- 🔒 Secure API key management using `.env`
- ⚠️ Handles invalid city names and network errors

---

## 🛠️ Technologies Used

- Python 3
- Requests
- python-dotenv
- OpenWeather API

---

## 📂 Project Structure

```text
Weather-App/
│
├── weather.py
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots/
│   ├── successful_output.png
│   └── invalid_city.png
└── .env (Not included)
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/AshishRaj2212/weather-app.git
cd weather-app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

```env
API_KEY=your_openweather_api_key
```

### 4. Run the application

```bash
python weather.py
```

---

## 📷 Sample Outputs

### ✅ Successful Weather Lookup

![Successful Output](screenshots/successful_output.png)

---

### ❌ Invalid City Input

![Invalid City](screenshots/invalid_city.png)

---

## 📚 Concepts Practiced

- REST API Integration
- HTTP GET Requests
- JSON Parsing
- Functions
- Dictionaries
- Exception Handling
- Environment Variables
- Clean Console Formatting

---

## 👨‍💻 Author

**Ashish Raj**