# Data Depth and Robust Multivariate Outliers

Data depth assigns centrality rankings to points in multivariate space, and robust estimators with high breakdown points resist contamination fractions that classical covariance estimates collapse under. This lesson develops Tukey halfspace depth counting hemispheres through points and spatial signs averaging unit directions, minimum covariance determinant estimation achieving fifty percent breakdown through subset search, and depth based trimmed means generalizing univariate robustness. Students finish by explaining why Mahalanobis distances fail exactly when outliers matter most, and how depth orders points without parametric assumptions.

Affine equivariant depths rank points invariantly under linear transformations, a requirement coordinatewise summaries violate embarrassingly. Tukey halfspace depth counts how many points lie in any closed halfspace through a candidate point, deepest points near multivariate medians. Spatial depth averages unit vectors toward points, yielding smooth rankings computable fast. Data depth regions nest from deepest contours outward, robust scatter and location functionals minimizing or averaging depth contours. Projection depth maximizes univariate depths over directions, resisting masking where outliers hide behind other outliers in coordinate views.

Minimum covariance determinant estimation searches subsets of half the data minimizing covariance determinant, attaining maximal breakdown against adversarial contamination. Concentration steps iterate determinant descent from random starts, deterministic starts seeded by robust elemental subsets in modern implementations. Reweighted estimators regain Gaussian efficiency after outlier identification through Mahalanobis distance trimming at chi squared quantiles. S estimators and MM estimators extend breakdown with efficiency tuning through M scaling equations. Classical Mahalanobis distances computed from contaminated means and covariances suffer masking and swamping simultaneously, the failure robust estimators exist to repair.

Depth based inference connects back to nonparametric theory. Depth trimmed means achieve robustness with equivariance inherited from depth geometry. Outlier detection thresholds calibrate depth quantiles against reference distributions estimated robustly, flagging points whose depth falls below contamination expected bands. Functional depths extend rankings to curve data compatible with functional analysis chapters earlier in this module. Depth functions thus unify ordering, robust estimation, and anomaly detection under one geometric primitive.

Depth based classification turns rankings into decision rules. The data depth based classifier assigns new points to the class in whose sample they attain greater depth, a nonparametric rule related to nearest neighbor methods through depth geometry. Depth curves plotting depths across directions support functional classification where curve data inherit depth rankings from integrated band depths. Bag depth and extremal depth variants count inclusion in convex hull bags through subsamples, granting robustness and visualization that single depth numbers compress away. Outlier labeling then becomes contour selection with contamination budgets stated explicitly.

Students should compute halfspace depths counting hemispheres through candidate points. Students should explain affine equivariance requirements for multivariate centrality rankings. Students should trace minimum covariance determinant subset search achieving maximal breakdown. Students should contrast robust reweighted efficiency recovery against initial high breakdown fits. Students should explain depth based classification assigning points by competing class depths.

Students should check that deepest points approximate multivariate medians under elliptical symmetry. Students should verify that halfspace depth vanishes for extreme outliers. Students should confirm that concentration steps decrease determinants monotonically. Students should recheck masking effects under classical Mahalanobis distances. Students should examine reweighting thresholds against chi squared calibration. Students should test whether projection depth exposes masked outliers in direction searches. Students should sanity check robust covariances against simulated contamination benchmarks.

Students should apply these mechanisms to a sensor network anomaly review. They should separate genuine multivariate extremes from coordinatewise artifacts in flags. They should verify predictions against robust distance rankings and depth contours. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram halfspace depth contours for a bivariate sample. They should calculate spatial depth signs for stated points. Finally, they should explain why classical distances mask the outliers they seek.

## Key ideas

- Depth ranks multivariate points by centrality geometrically.
- Halfspace depth counts hemispheres through candidate points.
- Affine equivariance makes rankings transformation invariant.
- Minimum covariance determinant achieves fifty percent breakdown.
- Reweighting recovers efficiency after robust identification.
