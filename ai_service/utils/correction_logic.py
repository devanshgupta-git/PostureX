def get_corrections(user_features, ideal_df, label):
    ideal_row = ideal_df[ideal_df['label'] == label]
    if ideal_row.empty:
        return {}

    ideal_row = ideal_row.iloc[0]
    corrections = {}

    for col in user_features.columns:
        if col in ideal_row:
            corrections[col] = ideal_row[col] - user_features.iloc[0][col]

    return corrections
