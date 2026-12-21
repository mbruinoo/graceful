#!/usr/bin/env python3
"""model.py CLASS: boosted trees on the stored 12-dot openings (at least 3 dots missing); AUC on held-out trees and on random 16..30-dot trees."""
import sys, numpy as np
from tab import load
from sklearn.ensemble import HistGradientBoostingClassifier as G
from sklearn.metrics import roc_auc_score as auc
from sklearn.inspection import permutation_importance
C = sys.argv[1]; ci = "TNBA".index(C); ix, X = load("out/f_opening.tsv"); rows = open("out/s_opening.tsv").read().split("\n")
m = (X[:, 0] == ci) & (X[:, ix["r"]] >= 3); X12 = X[m]; tr = np.unique([rows[i].split("\t")[5] for i in np.where(m)[0]], return_inverse=True)[1]
te = tr % 5 == 0; F = [k for k in ix if k not in ("cls", "live", "n")]; J = [ix[k] for k in F]
g = G(max_iter=250, learning_rate=.1).fit(X12[~te][:, J], X12[~te, 1]); p = g.predict_proba(X12[te][:, J])[:, 1]; y = X12[te, 1]
print(C, "held-out 12-dot trees: rows", te.sum(), "AUC model %.3f" % auc(y, p), " ".join("%s %.3f" % (k, max(auc(y, X12[te, ix[k]]), 1 - auc(y, X12[te, ix[k]]))) for k in ("Q", "nM", "imax", "PD", "mxgap")))
for q in (.5, .2, .1, .05): s = np.sort(p); hi = p >= np.quantile(p, 1 - q); lo = p <= np.quantile(p, q); print("  top %.0f%%: live %.4f   bottom %.0f%%: live %.4f" % (q * 100, y[hi].mean(), q * 100, y[lo].mean()))
ix2, R = load("out/x_r%s_1.tsv" % C); R = R[R[:, ix["r"]] >= 3]; p2 = g.predict_proba(R[:, J])[:, 1]; y2 = R[:, 1]
print("  random 16..30: rows", len(R), "live %.2f AUC model %.3f" % (y2.mean(), auc(y2, p2)), " ".join("%s %.3f" % (k, max(auc(y2, R[:, ix[k]]), 1 - auc(y2, R[:, ix[k]]))) for k in ("Q", "nM", "imax", "PD", "mxgap", "isum", "W0D", "nT", "mdeep", "moment", "inward", "posmx")))
pi = permutation_importance(g, X12[te][:8000][:, J], y[:8000], scoring="roc_auc", n_repeats=2, random_state=0).importances_mean
print("  importance", " ".join("%s %.3f" % (F[i], pi[i]) for i in np.argsort(-pi)[:14]))
