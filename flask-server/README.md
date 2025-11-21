# Flask Server

This project is a simple Flask web application that demonstrates how to set up a basic server with routes and configuration.

## Project Structure

```
flask-server
├── app
│   ├── __init__.py
│   ├── routes.py
│   └── config.py
├── tests
│   └── test_app.py
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd flask-server
   ```

2. **Create a virtual environment:**
   ```
   python3 -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```
   python run.py
   ```

## Usage

Once the server is running, you can access the application at `http://127.0.0.1:5000/`. The root URL will return a simple response.

## Testing

To run the tests, ensure your virtual environment is activated and run:
```
pytest tests/test_app.py
```

## License

This project is licensed under the MIT License.