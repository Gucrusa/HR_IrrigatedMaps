"""Modelling utilities for irrigated olive grove mapping (XGBoost)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    roc_curve,
    auc,
)
from xgboost import XGBClassifier
from sklearn.preprocessing import StandardScaler


@dataclass
class ModelResults:
    model: XGBClassifier
    scaler: Optional[StandardScaler]
    y_true: np.ndarray
    y_proba: np.ndarray
    y_pred: np.ndarray
    threshold: float
    metrics: dict
    fpr: np.ndarray
    tpr: np.ndarray
    roc_thresholds: np.ndarray
    roc_auc: float


def fit_xgb_classifier(
    X: np.ndarray,
    y: np.ndarray,
    scale: bool = True,
    **xgb_kwargs,
):
    """Fit an XGBoost classifier with optional feature scaling."""
    scaler = None
    X_scaled = X

    if scale:
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

    default_params = dict(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1,
    )
    default_params.update(xgb_kwargs)

    model = XGBClassifier(**default_params)
    model.fit(X_scaled, y)
    return model, scaler, X_scaled


def evaluate_classifier(
    model: XGBClassifier,
    X_scaled: np.ndarray,
    y_true: np.ndarray,
    threshold: float = 0.5,
) -> ModelResults:
    """Compute probabilities, derive predictions and evaluate a binary classifier."""
    y_proba = model.predict_proba(X_scaled)[:, 1]
    y_pred = (y_proba > threshold).astype(int)

    metrics = {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
        "confusion_matrix": confusion_matrix(y_true, y_pred),
        "classification_report": classification_report(y_true, y_pred, zero_division=0),
    }

    fpr, tpr, thr = roc_curve(y_true, y_proba)
    roc_auc_val = auc(fpr, tpr)

    return ModelResults(
        model=model,
        scaler=None,
        y_true=y_true,
        y_proba=y_proba,
        y_pred=y_pred,
        threshold=threshold,
        metrics=metrics,
        fpr=fpr,
        tpr=tpr,
        roc_thresholds=thr,
        roc_auc=roc_auc_val,
    )


def find_optimal_threshold(fpr: np.ndarray, tpr: np.ndarray, thr: np.ndarray) -> float:
    """Return the threshold that maximises the Youden J statistic (tpr - fpr)."""
    j_scores = tpr - fpr
    idx = j_scores.argmax()
    return float(thr[idx])
