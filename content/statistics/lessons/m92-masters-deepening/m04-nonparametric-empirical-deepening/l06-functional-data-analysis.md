# Functional Data Analysis

Functional data analysis treats observations as curves or surfaces measured over domains, extracting principal components of variation modes and regression effects of entire predictor functions. This lesson develops functional principal component analysis through covariance eigenfunctions estimated from smoothed covariances, scalar on function regression with penalized coefficient functions, and registration aligning curves by phase variation separate from amplitude. Students finish by explaining why curve data need eigensystems rather than covariance matrices, and how smoothing choices made before analysis become part of the inference.

Functional principal components are eigenfunctions of covariance operators estimated from pooled curve observations. Karhunen Loève expansions represent curves as mean plus scores times eigenfunctions, scores uncorrelated with variances equal to eigenvalues. Dense measurements permit direct covariance smoothing across pairs, sparse irregular measurements require pooled covariance estimation borrowing strength across subjects with few points each. Conditional score prediction given sparse observations uses Gaussian process formulas with uncertainty widening where sampling thins. Number of components selected by variance explained fractions or cross validation criteria analysts sensitivity check routinely.

Function on scalar regression models curve responses with covariate effects as coefficient functions. Scalar on function regression reverses the roles, integrating predictor curves against coefficient functions to predict scalar outcomes. Penalization through derivative penalties or basis expansions controls coefficient roughness, effective degrees of freedom tracing complexity as in smoothing spline lessons. Functional linear models with measurement error in predictor curves require correction methods since smoothing artifacts bias coefficient functions. Applications from growth curves to spectrum analysis institutionalize these models where domain theory interprets eigenfunctions physiologically or physically.

Registration aligns curves before amplitude analysis. Warping functions monotone mappings of domains align features occurring at subject specific phases, separating phase variation from amplitude variation that determines covariance structure. Landmark registration anchors known features, continuous registration optimizes alignment criteria jointly with mean estimation. Unregistered analyses conflate phase shifts with amplitude differences, eigenfunctions then mixing both variation types misleadingly. Joint models estimating warping and amplitude components iteratively have become standard practice where timing itself carries signal, as in gait cycles and speech articulation.

Clustering functional data groups curves by shape and timing. Distance metrics combining amplitude differences after registration with phase distances separate process subtypes that scalar summaries merge. K means algorithms in function space iterate centroid curves and assignments under metric choices analysts justify substantively. Longitudinal clustering additionally models transition probabilities between curve states over follow up, turning static groupings into progression pathway analyses clinicians use for disease staging.

Students should derive functional principal components from covariance eigenfunctions and score expansions. Students should trace sparse conditional score prediction from Gaussian process formulas. Students should contrast scalar on function against function on scalar regression directions. Students should explain registration separating phase variation from amplitude variation. Students should explain functional clustering grouping curves by registered shape distances.

Students should check that eigenfunctions estimated from smoothed covariances converge under dense designs. Students should verify that sparse score predictions widen intervals where observations thin. Students should confirm that coefficient function penalties control roughness traceably. Students should recheck warping identifiability against landmark anchors. Students should examine amplitude phase conflation in unregistered analyses. Students should test whether component counts stabilize substantive interpretations. Students should sanity check Karhunen Loève reconstructions against observed curves.

Students should apply these mechanisms to a longitudinal biomarker study. They should separate phase timing variation from amplitude progression in subject trajectories. They should verify predictions against registered and unregistered analyses jointly. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram functional principal component expansion for sample curves. They should calculate score predictions from sparse observation patterns. Finally, they should explain why curves need operator eigensystems rather than matrices.

## Key ideas

- Curves expand through covariance eigenfunctions into scores.
- Sparse designs predict scores conditionally with widening uncertainty.
- Function valued regressions penalize coefficient roughness.
- Registration separates phase shifts from amplitude variation.
- Smoothing choices become part of functional inference.
