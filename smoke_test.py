import sys, os
sys.path.insert(0, '.')
from src.data_loader import load_weekly, get_all_states

data = load_weekly()
states = get_all_states()
print(f'States loaded: {len(states)}')

ca = data['California']
print(f'California weeks: {len(ca)}')
print(f'Date range: {ca.index[0].date()} to {ca.index[-1].date()}')
print('data_loader: OK')

from src.feature_engineering import build_features, build_future_features
feat = build_features(ca)
print(f'Features shape: {feat.shape}')
print(f'Columns: {list(feat.columns)}')
print('feature_engineering: OK')
