"""
Configuration settings for the Time Series Forecasting System.

Customize these settings for different environments and use cases.
"""

import os
from pathlib import Path

# ─── Environment ───────────────────────────────────────────────────
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")  # development, staging, production

# ─── Paths ─────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).parent.absolute()
DATA_DIR = PROJECT_ROOT / "data"
SRC_DIR = PROJECT_ROOT / "src"
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
MODELS_DIR = ARTIFACTS_DIR / "models"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
LOGS_DIR = PROJECT_ROOT / "logs"

# Create necessary directories
MODELS_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Data files
DATA_FILE = DATA_DIR / "timeseries_data.csv"  # Update this path as needed
MODEL_RESULTS_FILE = ARTIFACTS_DIR / "model_selection_results.json"

# ─── API Configuration ─────────────────────────────────────────────
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_RELOAD = DEBUG
API_WORKERS = int(os.getenv("API_WORKERS", 1))
API_TITLE = "Time Series Forecasting API"
API_VERSION = "1.0.0"
API_DESCRIPTION = "Production-ready API for time series forecasting with multiple models"

"""
Configuration settings for the Time Series Forecasting System.

Customize these settings for different environments and use cases.
"""

import os
from pathlib import Path

# ─── Environment ───────────────────────────────────────────────────
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")  # development, staging, production

# ─── Paths ─────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).parent.absolute()
DATA_DIR = PROJECT_ROOT / "data"
SRC_DIR = PROJECT_ROOT / "src"
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
MODELS_DIR = ARTIFACTS_DIR / "models"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
LOGS_DIR = PROJECT_ROOT / "logs"

# Create necessary directories
MODELS_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)

# Data files
DATA_FILE = DATA_DIR / "Forecasting Case- Study.xlsx"
MODEL_RESULTS_FILE = ARTIFACTS_DIR / "model_selection_results.json"

# ─── API Configuration ─────────────────────────────────────────────
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_RELOAD = DEBUG
API_WORKERS = int(os.getenv("API_WORKERS", 4))

# ─── Logging Configuration ──────────────────────────────────────────
LOGGING_LEVEL = "DEBUG" if DEBUG else "INFO"
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# ─── Model Configuration ────────────────────────────────────────────
FORECAST_WEEKS = 8  # Number of weeks to forecast into the future
TRAIN_TEST_SPLIT = 0.8  # Train/test split ratio

# Models to train (when running quick_train.py)
MODELS_TO_RUN = ["prophet", "xgboost", "lstm"]  # Exclude "sarima" for speed
SKIP_SARIMA = True  # Skip SARIMA (takes very long with m=52)

# Metrics to track
METRICS = ["rmse", "mae", "mape"]

# ─── Feature Engineering ────────────────────────────────────────────
# Lag features for XGBoost and LSTM
LAGS = [1, 2, 4, 8, 13, 26, 52]  # 1, 2, 4, 8 weeks, 3 months, 6 months, 1 year

# Rolling window features
ROLLING_WINDOWS = [4, 13, 26, 52]  # 4 weeks, 3 months, 6 months, 1 year

# Include holiday features (requires 'holidays' package)
INCLUDE_HOLIDAYS = True
HOLIDAY_COUNTRY = "US"

# ─── LSTM Configuration ─────────────────────────────────────────────
LSTM_LOOKBACK = 52  # Number of weeks to look back
LSTM_EPOCHS = 50
LSTM_BATCH_SIZE = 32
LSTM_VALIDATION_SPLIT = 0.2
LSTM_EARLY_STOPPING = True

# ─── XGBoost Configuration ──────────────────────────────────────────
XGBOOST_N_ESTIMATORS = 100
XGBOOST_MAX_DEPTH = 6
XGBOOST_LEARNING_RATE = 0.1
XGBOOST_RANDOM_STATE = 42

# ─── Prophet Configuration ──────────────────────────────────────────
PROPHET_SEASONALITY_MODE = "multiplicative"  # or "additive"
PROPHET_YEARLY_SEASONALITY = True
PROPHET_WEEKLY_SEASONALITY = True
PROPHET_DAILY_SEASONALITY = False
PROPHET_INTERVAL_WIDTH = 0.95  # 95% confidence interval

# ─── ARIMA Configuration ────────────────────────────────────────────
ARIMA_ORDER = (1, 1, 1)  # (p, d, q)
ARIMA_MAX_P = 5
ARIMA_MAX_D = 2
ARIMA_MAX_Q = 5
ARIMA_SEASONAL = False  # Set to True for SARIMA
ARIMA_SEASONAL_ORDER = (1, 1, 1, 12)  # (P, D, Q, m)

# ─── Training Configuration ─────────────────────────────────────────
RANDOM_STATE = 42
VERBOSE = DEBUG
N_JOBS = -1  # Use all available cores
TEST_SIZE = 0.2  # Test set size

# ─── Performance Thresholds ─────────────────────────────────────────
MAX_MAPE = 100  # Maximum acceptable MAPE percentage
MIN_R2 = 0.0  # Minimum acceptable R² score

SARIMA_SEASONAL_ORDER = (1, 1, 1, 52)  # (P, D, Q, s) - s=52 for weekly seasonality

# ─── Database (if needed) ────────────────────────────────────────
# DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/db")

# ─── CORS Configuration (for API) ─────────────────────────────────
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_METHODS = ["*"]
CORS_ALLOW_HEADERS = ["*"]

# ─── Export all configuration ────────────────────────────────────────
if __name__ == "__main__":
    # Print all configuration when run as main
    import json
    config_dict = {
        k: v for k, v in locals().items()
        if not k.startswith("_") and not callable(v) and not isinstance(v, Path)
    }
    # Convert Path objects to strings for printing
    for k, v in locals().items():
        if isinstance(v, Path):
            config_dict[k] = str(v)
    
    print(json.dumps(config_dict, indent=2))
