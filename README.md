# Sales Forecasting System

A production-grade machine learning system for 8-week sales forecasting across all 50 US states using multiple time-series models.

## 📋 Overview

This project implements a comprehensive forecasting pipeline that:
- Loads weekly sales data for all US states
- Trains multiple models (SARIMA, Prophet, XGBoost, LSTM)
- Selects the best-performing model per state based on RMSE, MAE, and MAPE metrics
- Exposes forecasts via a FastAPI REST API

## 🏗️ Project Structure

```
.
├── data/                          # Input data
│   └── Forecasting Case- Study.xlsx
├── src/                           # Core source code
│   ├── data_loader.py            # Data loading utilities
│   ├── feature_engineering.py    # Feature creation
│   ├── model_selector.py         # Model selection pipeline
│   ├── trainer.py                # Model training logic
│   └── models/                   # Model implementations
│       ├── arima_model.py
│       ├── prophet_model.py
│       ├── xgboost_model.py
│       └── lstm_model.py
├── api/                           # FastAPI application
│   └── main.py                   # REST endpoints
├── artifacts/
│   ├── model_selection_results.json   # Performance metrics
│   └── models/                        # Trained model files (.pkl)
├── notebooks/                     # Jupyter notebooks (for analysis)
├── quick_train.py                # Quick training script
├── smoke_test.py                 # Basic functionality test
├── requirements.txt              # Python dependencies
├── config.py                     # Configuration settings
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. **Clone the repository**
   ```bash
   cd path/to/project
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Quick Test

Run the smoke test to verify everything is working:
```bash
python smoke_test.py
```

Expected output:
```
States loaded: 43
California weeks: [X]
Date range: YYYY-MM-DD to YYYY-MM-DD
data_loader: OK
Features shape: (X, Y)
Columns: [...]
feature_engineering: OK
```

## 📊 Usage

### 1. Train Models

Train Prophet, XGBoost, and LSTM on all states (SARIMA skipped for speed):
```bash
python quick_train.py
```

This will:
- Load weekly sales data for 43 states
- Train 3 models per state
- Compare metrics (RMSE, MAE, MAPE)
- Select the best model per state
- Save results to `artifacts/model_selection_results.json`
- Save trained models to `artifacts/models/`

### 2. Run the REST API

Start the FastAPI server:
```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

**API Endpoints:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check / welcome |
| `/states` | GET | List all available states |
| `/forecast/{state}` | GET | Get 8-week forecast for a state |
| `/forecast/batch` | POST | Batch forecast for multiple states |
| `/models/{state}` | GET | Model selection results for a state |
| `/models/summary` | GET | Summary of best models across all states |
| `/health` | GET | Detailed health check |

**Example Requests:**

Get forecast for California:
```bash
curl http://localhost:8000/forecast/California
```

Batch forecast:
```bash
curl -X POST http://localhost:8000/forecast/batch \
  -H "Content-Type: application/json" \
  -d '{"states": ["California", "Texas", "New York"]}'
```

View API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📈 Model Performance

Model selection results are saved in `artifacts/model_selection_results.json`. Each state has metrics for all trained models:

```json
{
  "state": "California",
  "best_model": "prophet",
  "metrics": {
    "prophet": { "rmse": ..., "mae": ..., "mape": ... },
    "xgboost": { "rmse": ..., "mae": ..., "mape": ... },
    "lstm": { "rmse": ..., "mae": ..., "mape": ... }
  }
}
```

## 🔧 Configuration

Edit `config.py` to customize:
- API host and port
- Model paths
- Data file locations
- Logging levels
- Feature parameters

## 📦 Dependencies

- **pandas**, **numpy**: Data manipulation
- **statsmodels**: SARIMA implementation
- **pmdarima**: Auto ARIMA
- **prophet**: Facebook's time-series forecasting
- **xgboost**: Gradient boosting
- **tensorflow**: LSTM neural networks
- **fastapi**, **uvicorn**: REST API
- **scikit-learn**: ML utilities
- **joblib**: Model serialization
- **matplotlib**, **seaborn**: Visualization

See `requirements.txt` for exact versions.

## 🧪 Testing

Run smoke tests to verify core functionality:
```bash
python smoke_test.py
```

This tests:
- Data loading
- Feature engineering
- Import paths

## 📝 Model Details

### Prophet
- Facebook's time-series forecasting tool
- Handles seasonality and trends
- Best for data with clear patterns

### XGBoost
- Gradient boosting on tabular features
- Fast training and prediction
- Handles non-linear relationships

### LSTM
- Long Short-Term Memory neural networks
- Deep learning approach
- Captures temporal dependencies

### SARIMA
- Seasonal AutoRegressive Integrated Moving Average
- Classical statistical approach
- Excellent for seasonal data (but slow)

## 🔒 Data Privacy

The `artifacts/models/` directory contains trained models but no raw sales data.

## 📄 License

[Add your license here]

## 👤 Author

[Abhishek Kumar]

## 🤝 Contributing

1. Create a feature branch
2. Make changes
3. Test with `smoke_test.py`
4. Submit a pull request

## 🐛 Troubleshooting

**Issue**: Import errors
- Solution: Ensure `sys.path.insert(0, '.')` is set in your scripts

**Issue**: Model files not found
- Solution: Run `quick_train.py` first to generate trained models

**Issue**: API port already in use
- Solution: Change port with `--port 9000` flag

## 📞 Support

For issues or questions, refer to the API documentation at `/docs` when the server is running.
