
## Prerequisites

- Python 3.10+
- Git
- Required API keys (see Environment Setup)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/SJS-17/Virtual-Cane-for-Visually-Impaired.git
cd Virtual-Cane-for-Visually-Impaired
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

macOS/Linux:

```bash
source venv/bin/activate
```

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Setup

Create your local environment file:

```bash
cp .env.example .env
```

Add your own API keys and configuration values to `.env`.

**Never commit your `.env` file or share your API keys.**

## Running the Project

```bash
python3 app.py
```

## Project Structure

- `requirements.txt`: Python dependencies
- `.env.example`: Environment variable template


