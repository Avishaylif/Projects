# import pandas as pd
# import zipfile
# import numpy as np
# import matplotlib.pyplot as plt
# from datetime import datetime
#
# from imblearn.over_sampling import SMOTE
# from sklearn.ensemble import RandomForestClassifier, VotingClassifier
#
# # Load zip file
# import sns as sns
# from sklearn.metrics import precision_score, f1_score, accuracy_score, \
#     recall_score
# from sklearn.model_selection import train_test_split
# from xgboost import XGBClassifier
#
# zf = zipfile.ZipFile('data.zip')
# # Load train data
# df_wafers = pd.read_csv(zf.open('wafers_train.csv'))
# print(df_wafers.head())  # To see the first few rows of the training data
#
# # Load test data
# df_wafers_test = pd.read_csv(zf.open('wafers_test.csv'))
# print(df_wafers_test.head())  # To see the first few rows of the test data
#
# def plot_wafer_maps(wafer_df_list, figsize, labels=True):
#     """
#     Plot wafer maps for list of df of wafers
#
#     :param wafer_df_list: list, The list of df's of the wafers
#     :param figsize: int, the size of the figsize height
#     :param labels: bool, Whether to show the layer of labels (based on column 'IsScratchDie')
#
#     :return: None
#     """
#
#     def plot_wafer_map(wafer_df, ax, map_type):
#         wafer_size = len(wafer_df)
#         s = 2 ** 17 / (wafer_size)
#         if map_type == 'Label':
#             mes = 'Scratch Wafer' if (wafer_df['IsScratchDie'] == True).sum() > 0 else 'Non-Scratch Wafer'
#         else:
#             mes = 'Yield: ' + str(round((wafer_df['IsGoodDie']).sum() / (wafer_df['IsGoodDie']).count(), 2))
#
#         ax.set_title(
#             f'{map_type} | Wafer Name: {wafer_df["WaferName"].iloc[0]}, \nSum: {len(wafer_df)} dies. {mes}',
#             fontsize=20)
#         ax.scatter(wafer_df['DieX'], wafer_df['DieY'], color='green',
#                    marker='s', s=s)
#
#         bad_bins = wafer_df.loc[wafer_df['IsGoodDie'] == False]
#         ax.scatter(bad_bins['DieX'], bad_bins['DieY'], color='red', marker='s', s=s)
#
#         if map_type == 'Label':
#             scratch_bins = wafer_df.loc[(wafer_df['IsScratchDie'] == True) & (wafer_df['IsGoodDie'] == False)]
#             ax.scatter(scratch_bins['DieX'], scratch_bins['DieY'], color='blue', marker='s', s=s)
#
#             ink_bins = wafer_df.loc[(wafer_df['IsScratchDie'] == True) & (wafer_df['IsGoodDie'] == True)]
#             ax.scatter(ink_bins['DieX'], ink_bins['DieY'], color='yellow', marker='s', s=s)
#
#             ax.legend(['Good Die', 'Bad Die', 'Scratch Die', 'Ink Die'], fontsize=8)
#         else:
#             ax.legend(['Good Die', 'Bad Die'], fontsize=8)
#
#         ax.axes.get_xaxis().set_visible(False)
#         ax.axes.get_yaxis().set_visible(False)
#
#     if labels:
#         fig, ax = plt.subplots(2, len(wafer_df_list), figsize=(figsize * len(wafer_df_list), figsize * 2))
#         for idx1, wafer_df in enumerate(wafer_df_list):
#             for idx2, map_type in enumerate(['Input', 'Label']):
#                 plot_wafer_map(wafer_df, ax[idx2][idx1], map_type)
#     else:
#         fig, ax = plt.subplots(1, len(wafer_df_list), figsize=(figsize * len(wafer_df_list), figsize))
#         for idx, wafer_df in enumerate(wafer_df_list):
#             plot_wafer_map(wafer_df, ax[idx], 'Input')
#
#     plt.show()
#
# # # Select a sample of wafers to plot
# n_samples = 4
# list_sample_train = [df_wafers.groupby('WaferName').get_group(group) for group in df_wafers['WaferName'].value_counts().sample(n_samples, random_state=20).index]
# plot_wafer_maps(list_sample_train, figsize=8, labels=True)
#
# list_sample_test = [df_wafers_test.groupby('WaferName').get_group(group) for group in df_wafers_test['WaferName'].value_counts().sample(n_samples, random_state=20).index]
# plot_wafer_maps(list_sample_test, figsize=8, labels=False)
#
# # # solution
# # solution
# # Final Scratch Detection Model
# import pandas as pd
# import zipfile
# import numpy as np
# import matplotlib.pyplot as plt
# import time
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score
# from sklearn.ensemble import RandomForestClassifier, VotingClassifier
# from xgboost import XGBClassifier
# from imblearn.over_sampling import SMOTE
# from sklearn.neighbors import KDTree
#
# start_time = time.time()
#
# # --- Load Data ---
# zf = zipfile.ZipFile('data.zip')
# df_wafers = pd.read_csv(zf.open('wafers_train.csv'))
# df_wafers_test = pd.read_csv(zf.open('wafers_test.csv'))
#
# print(f"Train Samples: {len(df_wafers)} | Test Samples: {len(df_wafers_test)}")
# print(f"Defective Dies (Train): {(~df_wafers['IsGoodDie']).sum()}")
# print(f"Scratch Dies (Train): {df_wafers['IsScratchDie'].sum()}")
#
# # --- Feature Engineering Function ---
# def feature_engineering(df):
#     df = df.copy()
#     df['DieX_norm'] = df.groupby('WaferName')['DieX'].transform(lambda x: (x - x.min()) / (x.max() - x.min() + 1))
#     df['DieY_norm'] = df.groupby('WaferName')['DieY'].transform(lambda y: (y - y.min()) / (y.max() - y.min() + 1))
#     df['distance_from_center'] = np.sqrt((df['DieX_norm'] - 0.5) ** 2 + (df['DieY_norm'] - 0.5) ** 2)
#     df['xy_ratio'] = df['DieX_norm'] / (df['DieY_norm'] + 0.1)
#     df['wafer_bad_count'] = df.groupby('WaferName')['IsGoodDie'].transform(lambda x: (~x).sum())
#     df['wafer_bad_ratio'] = df['wafer_bad_count'] / df.groupby('WaferName')['IsGoodDie'].transform('count')
#
#     densities_r3, densities_r5, densities_r7 = [], [], []
#     for wafer, group in df.groupby('WaferName'):
#         coords = group[['DieX', 'DieY']].values
#         tree = KDTree(coords)
#         bad_mask = ~group['IsGoodDie'].values
#         for point in coords:
#             densities_r3.append(bad_mask[tree.query_radius([point], r=3)[0]].sum())
#             densities_r5.append(bad_mask[tree.query_radius([point], r=5)[0]].sum())
#             densities_r7.append(bad_mask[tree.query_radius([point], r=7)[0]].sum())
#     df['bad_density_r3'] = densities_r3
#     df['bad_density_r5'] = densities_r5
#     df['bad_density_r7'] = densities_r7
#
#     neighbor_offsets = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
#     bad_neighbors = []
#     wafer_maps = {w: {(x, y): good for x, y, good in zip(g.DieX, g.DieY, g.IsGoodDie)} for w, g in df.groupby('WaferName')}
#     for idx, row in df.iterrows():
#         wafer = row['WaferName']
#         x, y = row['DieX'], row['DieY']
#         count = sum(not wafer_maps[wafer].get((x + dx, y + dy), True) for dx, dy in neighbor_offsets)
#         bad_neighbors.append(count)
#     df['bad_neighbors_count'] = bad_neighbors
#
#     df['defect_sequence'] = df['bad_neighbors_count'] + df['bad_density_r3']
#     df['scratch_orientation'] = np.where(df['DieX_norm'] > df['DieY_norm'], 1, 0)
#     return df
#
# print("\nRunning Feature Engineering...")
# df_train_features = feature_engineering(df_wafers)
# df_test_features = feature_engineering(df_wafers_test)
#
# # --- Model Training ---
# features = ['bad_neighbors_count', 'bad_density_r3', 'bad_density_r5', 'bad_density_r7',
#             'DieX_norm', 'DieY_norm', 'distance_from_center', 'xy_ratio',
#             'wafer_bad_count', 'wafer_bad_ratio', 'defect_sequence', 'scratch_orientation']
#
# target = 'IsScratchDie'
# X = df_train_features[features]
# y = df_train_features[target]
#
# X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
#
# smote = SMOTE(random_state=42, sampling_strategy=0.3)
# X_train_res, y_train_res = smote.fit_resample(X_train, y_train)
#
# # Dynamic scale_pos_weight
# dynamic_weight = (y_train_res == 0).sum() / (y_train_res == 1).sum()
#
# print("\nTraining Ensemble Model...")
# xgb = XGBClassifier(scale_pos_weight=dynamic_weight, use_label_encoder=False, eval_metric='logloss')
# rf = RandomForestClassifier(n_estimators=100, random_state=42)
# ensemble = VotingClassifier(estimators=[('xgb', xgb), ('rf', rf)], voting='soft', n_jobs=1)
# ensemble.fit(X_train_res, y_train_res)
#
# # --- Threshold Optimization ---
# print("\n--- Threshold Tuning ---")
# y_val_prob = ensemble.predict_proba(X_val)[:, 1]
# thresholds = np.arange(0.3, 0.75, 0.05)
#
# results = []
# for t in thresholds:
#     preds = (y_val_prob >= t).astype(int)
#     results.append({
#         'Threshold': t,
#         'Precision': precision_score(y_val, preds, zero_division=0),
#         'Recall': recall_score(y_val, preds),
#         'F1': f1_score(y_val, preds),
#         'Accuracy': accuracy_score(y_val, preds)
#     })
# results_df = pd.DataFrame(results)
# print(results_df)
#
# best_row = results_df.loc[results_df['F1'].idxmax()]
# best_thresh = best_row['Threshold']
# print(f"\nSelected Threshold: {best_thresh} | F1: {best_row['F1']:.4f} | Precision: {best_row['Precision']:.4f} | Recall: {best_row['Recall']:.4f} | Accuracy: {best_row['Accuracy']:.4f}")
#
# plt.figure(figsize=(12, 6))
# plt.plot(results_df['Threshold'], results_df['F1'], label='F1 Score', marker='o')
# plt.plot(results_df['Threshold'], results_df['Precision'], label='Precision', marker='x')
# plt.plot(results_df['Threshold'], results_df['Recall'], label='Recall', marker='s')
# plt.plot(results_df['Threshold'], results_df['Accuracy'], label='Accuracy', marker='d')
# plt.xlabel('Threshold')
# plt.ylabel('Score')
# plt.title('Metrics vs Threshold')
# plt.legend()
# plt.grid(True)
# plt.show()
#
# # --- Feature Importance ---
# xgb_model = ensemble.named_estimators_['xgb']
# importances = pd.Series(xgb_model.feature_importances_, index=features).sort_values(ascending=False)
# print("\n--- Feature Importance ---")
# print(importances)
#
# importances.plot(kind='barh', figsize=(10,6), title='Feature Importance')
# plt.grid(True)
# plt.show()
#
# # --- Predict Test Set ---
# print("\nPredicting on Test Set...")
# X_test_final = df_test_features[features]
# test_probs = ensemble.predict_proba(X_test_final)[:, 1]
# test_preds = (test_probs >= best_thresh).astype(int)
#
# df_test_features['Predicted_IsScratchDie'] = test_preds
# submission = df_test_features[['WaferName', 'DieX', 'DieY', 'Predicted_IsScratchDie']]
# submission.to_csv('scratch_predict.csv', index=False)
# print(f"\nPredictions saved to scratch_predict.csv")
#
# print(f"\nTotal runtime: {(time.time() - start_time) / 60:.2f} minutes")
#
#
# df_preds = pd.read_csv('scratch_predict.csv')
# bool_preds = df_preds['Predicted_IsScratchDie'].astype(bool)
# submission = df_wafers_test.copy()
# submission['IsScratchDie'] = bool_preds
# submission.to_csv('scratch_predictions.csv', index=False)
# print("Submission file created: scratch_predictions.csv")


from sympy import symbols, Poly

def func():
    #list of num n taht is n<27 and gcd(n, 27) != 1
    v_values = [i for i in range(64)]

    # Search for a pair (f, v) such that f(v) % 27 == 0
    results = []
    for num in v_values:
        results.append((num, (((num**6)+((num**2))+1) % 64)))
    return results

if __name__ == "__main__":
    results = func()
    print(results)


