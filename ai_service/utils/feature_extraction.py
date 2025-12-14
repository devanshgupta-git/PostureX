import numpy as np
import pandas as pd

LANDMARK_MAP = {
    'Nose': 0,
    'R_Shoulder': 11, 'L_Shoulder': 12,
    'R_Elbow': 13, 'L_Elbow': 14,
    'R_Wrist': 15, 'L_Wrist': 16,
    'R_Hip': 23, 'L_Hip': 24,
    'R_Knee': 25, 'L_Knee': 26,
    'R_Ankle': 27, 'L_Ankle': 28,
    'R_Heel': 29, 'L_Heel': 30
}

def calculate_distance(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))

def calculate_angle(a, b, c):
    a, b, c = np.array(a), np.array(b), np.array(c)
    ba, bc = a - b, c - b
    cosine = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
    return np.degrees(np.arccos(np.clip(cosine, -1, 1)))

def extract_features(landmarks):
    def get_coord(name):
        lm = landmarks[LANDMARK_MAP[name]]
        return np.array([lm['x'], lm['y'], lm['z']])

    mid_shoulder = (get_coord('R_Shoulder') + get_coord('L_Shoulder')) / 2
    mid_hip = (get_coord('R_Hip') + get_coord('L_Hip')) / 2
    baseline = np.linalg.norm(mid_shoulder - mid_hip) or 1.0

    features = {}

    angle_triads = [
        ('R_Shoulder', 'R_Elbow', 'R_Wrist', 'R_Elbow'),
        ('L_Shoulder', 'L_Elbow', 'L_Wrist', 'L_Elbow'),
        ('R_Hip', 'R_Knee', 'R_Ankle', 'R_Knee'),
        ('L_Hip', 'L_Knee', 'L_Ankle', 'L_Knee'),
    ]

    for A, B, C, prefix in angle_triads:
        features[f'{prefix}_Angle'] = calculate_angle(
            get_coord(A), get_coord(B), get_coord(C)
        )

    features['Leg_Separation_Ratio'] = calculate_distance(
        get_coord('R_Ankle'), get_coord('L_Ankle')
    ) / baseline

    return pd.DataFrame([features])
