"""
Offers a collection of variational distributions.

Alias: var_dists
"""

from .base import VariationalDistribution
from .non_bayesian import NonBayesian
from .normal import MeanFieldNormalVarDist
from .student_t import MeanFieldStudentTVarDist

VarDist = VariationalDistribution
MFStudentTVarDist = MeanFieldStudentTVarDist
MFNormalVarDist = MeanFieldNormalVarDist

__all__ = [
    "MeanFieldNormalVarDist",
    "MeanFieldStudentTVarDist",
    "MFNormalVarDist",
    "MFStudentTVarDist",
    "NonBayesian",
    "VarDist",
    "VariationalDistribution",
]
