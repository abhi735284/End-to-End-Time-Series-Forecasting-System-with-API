"""
Quick train script - trains Prophet, XGBoost, LSTM on all 43 states.
SARIMA is skipped for speed (takes very long with seasonal m=52).
"""
import sys, os, logging
sys.path.insert(0, '.')

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("quick_train")

from src.data_loader import load_weekly
from src.model_selector import run_selection_pipeline
from src.models import xgboost_model, prophet_model, lstm_model

logger.info("Loading weekly data...")
weekly_data = load_weekly()
logger.info(f"Loaded {len(weekly_data)} states")

# Run model selection: Prophet vs XGBoost vs LSTM
logger.info("\nRunning model selection (Prophet / XGBoost / LSTM)...")
results = run_selection_pipeline(
    weekly_data,
    models_to_run=["prophet", "xgboost", "lstm"],
    save_results=True,
)

# Re-train winners on full data
logger.info("\nRe-training winners on full data...")
artifacts_dir = os.path.join("artifacts", "models")
os.makedirs(artifacts_dir, exist_ok=True)

trained_count = 0
for state, result in results.items():
    best = result.get("best_model", "xgboost")
    series = weekly_data[state]
    try:
        if best == "prophet":
            prophet_model.train(state, series, save=True)
        elif best == "xgboost":
            xgboost_model.train(state, series, save=True)
        elif best == "lstm":
            lstm_model.train(state, series, save=True)
        trained_count += 1
        logger.info(f"  [{trained_count}/{len(results)}] {state} → {best.upper()} trained")
    except Exception as e:
        logger.error(f"  Failed {state}: {e}")

logger.info(f"\n✓ Training complete! {trained_count}/{len(results)} states trained.")
logger.info("Start the API with: uvicorn api.main:app --reload --port 8000")
