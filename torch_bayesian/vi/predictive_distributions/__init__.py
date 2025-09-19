"""
Offers a collection of predictive distributions.

Alias: pred_dists
"""

from .base import PredictiveDistribution
from .categorical import CategoricalPredictiveDistribution
from .non_bayesian import NonBayesianPredictiveDistribution
from .normal import MeanFieldNormalPredictiveDistribution

PredDist = PredictiveDistribution
MFNormalPredDist = MeanFieldNormalPredictiveDistribution
CategoricalPredDist = CategoricalPredictiveDistribution
NonBayesianPredDist = NonBayesianPredictiveDistribution

__all__ = [
    "CategoricalPredDist",
    "CategoricalPredictiveDistribution",
    "MFNormalPredDist",
    "MeanFieldNormalPredictiveDistribution",
    "NonBayesianPredDist",
    "NonBayesianPredictiveDistribution",
    "PredDist",
    "PredictiveDistribution",
]
