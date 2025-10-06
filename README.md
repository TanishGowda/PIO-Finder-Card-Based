# File My RTI - Department Finder

A professional web application that helps users identify the correct government department and PIO (Public Information Officer) details for filing RTI (Right to Information) applications in India.

## Features

- 🎯 **Smart Issue Analysis**: Uses OpenAI to understand user issues in plain English
- 🗺️ **State-Based Routing**: Automatically determines state or central department based on user's location
- 📋 **Comprehensive PIO Details**: Provides complete contact information including address, email, and phone
- 🎨 **Professional UI**: Clean, modern interface with blue and white color scheme
- ⚡ **Fast & Responsive**: Built with React and FastAPI for optimal performance

## Tech Stack

### Frontend
- React 18
- Vite
- Axios
- CSS3

### Backend
- Python 3.8+
- FastAPI
- OpenAI API
- Uvicorn

## Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v16 or higher) - [Download here](https://nodejs.org/)
- **Python** (v3.8 or higher) - [Download here](https://www.python.org/downloads/)
- **OpenAI API Key** - [Get one here](https://platform.openai.com/api-keys)

## Installation & Setup

Follow these step-by-step instructions to run the application:

### Step 1: Clone/Download the Project

If you received this as a folder, navigate to it:
```bash
cd PIO
```

### Step 2: Set Up the Backend

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a Python virtual environment:**
   
   **On Windows:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your OpenAI API key:**
   
   Create a file named `.env` in the `backend` folder with the following content:
   ```
   OPENAI_API_KEY=your_actual_openai_api_key_here
   ```
   
   **Important:** Replace `your_actual_openai_api_key_here` with your real OpenAI API key.

5. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```
   
   You should see output like:
   ```
   INFO:     Uvicorn running on http://127.0.0.1:8000
   ```
   
   ✅ **Keep this terminal window open** - the backend server needs to keep running.

### Step 3: Set Up the Frontend

1. **Open a NEW terminal window/tab** (keep the backend terminal running)

2. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```
   
   (If you're in the backend folder, use `cd ../frontend`)

3. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

4. **Start the development server:**
   ```bash
   npm run dev
   ```
   
   You should see output like:
   ```
   VITE v5.4.8  ready in 500 ms
   ➜  Local:   http://localhost:3000/
   ```

5. **Open your browser:**
   
   Navigate to: **http://localhost:3000**

🎉 **The application should now be running!**

## How to Use

1. **Select Your State**: Choose your state/UT from the dropdown menu on the right
2. **Describe Your Issue**: Enter your RTI-related issue in plain English in the text area
3. **Click "Find Department"**: The system will analyze your issue and display:
   - A summary of your issue
   - The appropriate department(s) (state and/or central)
   - Complete PIO contact details (name, address, email, phone)
4. **View Results**: Copy the PIO details to file your RTI application

### Example Queries

- "I need information about school construction funds in my area"
- "Railway ticket booking refund status"
- "Information about road construction project in my locality"
- "Details about electricity connection application"
- "Status of my ration card application"

## Project Structure

```
PIO/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # Environment variables (create this)
├── frontend/
│   ├── public/
│   │   └── logo.png        # Application logo
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── App.css         # Styles
│   │   ├── main.jsx        # React entry point
│   │   └── index.css       # Global styles
│   ├── index.html          # HTML template
│   ├── package.json        # Node dependencies
│   └── vite.config.js      # Vite configuration
└── README.md               # This file
```

## Troubleshooting

### Backend Issues

**Error: "No module named 'fastapi'"**
- Solution: Make sure you activated the virtual environment and ran `pip install -r requirements.txt`

**Error: "OpenAI API key not found"**
- Solution: Create the `.env` file in the backend folder with your API key

**Error: "Port 8000 already in use"**
- Solution: Either kill the process using port 8000, or change the port in the uvicorn command:
  ```bash
  uvicorn main:app --reload --port 8001
  ```
  (Also update the `API_BASE_URL` in `frontend/src/App.jsx` to match)

### Frontend Issues

**Error: "Cannot find module"**
- Solution: Run `npm install` in the frontend directory

**Error: "Failed to fetch states"**
- Solution: Make sure the backend server is running on http://localhost:8000

**Error: "Network Error"**
- Solution: Check that both frontend and backend servers are running and CORS is properly configured

## API Endpoints

### Backend API

- `GET /` - Health check
- `GET /api/states` - Get list of Indian states and UTs
- `POST /api/analyze-issue` - Analyze user issue and return department info
  ```json
  Request:
  {
    "issue": "string",
    "state": "string"
  }
  
  Response:
  {
    "issue_summary": "string",
    "departments": [
      {
        "name": "string",
        "type": "string",
        "state": "string",
        "pio_name": "string",
        "address": "string",
        "email": "string",
        "phone": "string"
      }
    ],
    "message": "string (optional)"
  }
  ```

## Stopping the Application

1. **Stop the frontend**: Press `Ctrl+C` in the frontend terminal
2. **Stop the backend**: Press `Ctrl+C` in the backend terminal
3. **Deactivate virtual environment** (optional):
   ```bash
   deactivate
   ```

## Important Notes

- ⚠️ **OpenAI API Key**: You need a valid OpenAI API key with available credits
- ⚠️ **Internet Connection**: Required for OpenAI API calls
- 📝 **Out of Scope Queries**: The system will respond with a specific message if the query is not RTI-related
- 🔐 **Security**: Never commit the `.env` file to version control (it contains your API key)

## Future Enhancements

- Add more state departments and PIOs
- Support for multiple languages
- RTI application form generator
- Track RTI application status
- Email notification system

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Ensure all prerequisites are installed correctly
3. Verify your OpenAI API key is valid and has credits

## License

This project is created for educational and public service purposes.

---

**Built with ❤️ for transparency and citizen empowerment**

