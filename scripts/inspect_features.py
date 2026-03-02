import joblib, os
path = r'd:\project\rhea_soil\rhea_soil\models\train_features.pkl'
print('exists', os.path.exists(path))
features = joblib.load(path)
print('count', len(features))
print(features[:20])
