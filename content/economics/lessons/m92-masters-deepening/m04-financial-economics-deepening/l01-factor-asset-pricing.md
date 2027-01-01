# Asset Pricing Factor Models and Arbitrage

Factor models decompose expected returns into exposures to systematic risk factors, and arbitrage pricing theory connects those exposures to linear expected return restrictions under no arbitrage conditions. This lesson develops APT diversification logic deriving approximate linear factor structure from many assets, CAPM as single factor special case with market portfolio observable only through proxies, and empirical factor proliferation debates over which anomalies survive out of sample and transaction costs. Students finish by explaining why expected returns can be linear in factors without any equilibrium model, and when factor discovery becomes data mining in disguise.

Arbitrage pricing theory begins from diversification: idiosyncratic risks wash out in large portfolios, leaving systematic factor exposures determining expected returns approximately. Factor structures need not derive from equilibrium optimization, only from covariance restrictions and no asymptotic arbitrage. Exact linear pricing requires complete factor spans in finite economies, Ross asymptotic arguments extending approximate relations as asset counts grow. Beta representations price expected returns through factor loadings times factor risk premia, premium signs identifying rewarded systematic risks theoretically or empirically.

CAPM restricts the factor to the market portfolio of all wealth, an observable proxy problem Roll critiqued as rendering tests joint hypotheses about proxy adequacy. Fama French three factor models added size and value factors from characteristic sorted portfolios, explaining cross sectional return patterns through firm characteristics correlated with distress and investment cycles. Momentum factors added trend exposures across asset classes. Hundreds of published factors followed, replication studies sorting robust premia from data mined discoveries through out of sample and international evidence. Characteristic versus covariance interpretations debate whether factors price risks or proxy mispricing catering to investor preferences.

Stochastic discount factor formulations unify the menu. Any arbitrage free pricing kernel represents expected returns as covariances with kernel innovations, factor models specifying kernel loadings on observed state variables. Hansen Jagannathan bounds restrict kernel volatility implied by Sharpe ratios observed, calibration discipline against implausibly smooth kernels. Useful factor models must price test assets out of sample net of costs, the hurdle professional allocation applies before adoption. Factor zoo proliferation is therefore a reporting standards problem as much as a theory problem, preregistration style discipline entering empirical asset pricing norms.

Fama MacBeth cross sectional regressions operationalize factor pricing tests. Period by period cross sectional regressions of returns on characteristics or betas yield time series of premia whose averages test linear restrictions. Shanken corrections adjust standard errors for estimated betas treated as generated regressors, a finite sample discipline early applications omitted. GMM implementations estimate pricing kernels directly from moment conditions E of kernel times excess returns equals zero, unifying factor discovery and restriction testing under one estimation framework.

Students should derive approximate linear factor pricing from diversification arguments. Students should trace CAPM single factor restrictions against proxy measurement problems. Students should explain stochastic discount factor representations unifying factor models. Students should evaluate factor discoveries against out of sample replication standards. Students should explain Shanken corrections for generated beta regressors in pricing tests.

Students should check that idiosyncratic risks vanish in diversified portfolios asymptotically. Students should verify that factor loadings estimate systematic exposures reliably. Students should confirm that Hansen Jagannathan bounds constrain kernel volatility. Students should recheck characteristic sorted factors against covariance beta interpretations. Students should examine momentum persistence across international markets. Students should test whether published premia survive transaction cost adjustments. Students should sanity check out of sample pricing errors against in sample fits.

Students should apply these mechanisms to a proposed smart beta product evaluation. They should separate risk premium evidence from characteristic relabeling in factor claims. They should verify predictions against holdout period performance net of costs. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram factor decomposition of expected returns into loadings and premia. They should calculate stochastic discount factor bounds from stated Sharpe ratios. Finally, they should explain why APT needs no equilibrium model.

## Key ideas

- Diversification leaves systematic factor exposures priced.
- APT derives linear pricing without equilibrium optimization.
- CAPM restricts exposure to the unobservable market portfolio.
- Factor proliferation demands out of sample replication discipline.
- Discount factor volatility bounds restrict admissible kernels.
