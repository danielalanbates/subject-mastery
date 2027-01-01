# Poisson Processes and Point Processes

Poisson processes count events in time with independent Poisson increments proportional to interval length, and point process theory generalizes arrivals to marked, clustered, and self exciting patterns on lines and planes. This lesson develops homogeneous Poisson construction through exponential interarrivals and thinning superposition operations, inhomogeneous rates with compensator integrals governing detection, and Hawkes self excitation modeling contagion in event sequences from aftershocks to trading bursts. Students finish by explaining why memoryless interarrivals force Poisson counts uniquely, and how branching representations separate exogenous immigrants from triggered offspring.

Homogeneous Poisson processes combine independent stationary increments with counts Poisson in elapsed durations. Exponential interarrival equivalence follows from memorylessness, each characterization defining the others. Thinning randomly deletes events with probability p producing a lower rate Poisson process independent of deleted marks. Superposition merges independent Poisson streams into summed rates. Order statistics of events conditional on total counts distribute uniformly, a fact queueing and reliability calculations exploit for conditional arrival patterns. Splitting classification by independent marks preserves Poisson character per class.

Inhomogeneous processes modulate rates by deterministic functions lambda of t with compensators integrating rates over intervals. Time rescaling transforms inhomogeneous streams to unit rate homogeneous processes, the proof engine behind likelihood formulas and simulation by inversion. Covariate driven intensities in Cox processes randomize rates through latent fields, producing overdispersed marginal counts clustering where fields peak. Log Gaussian Cox processes model spatial point patterns in ecology where environment drives occurrence surfaces. Likelihoods factor through compensators and event intensities, conditioning analyses practitioners implement through quadrature approximations.

Hawkes processes feed events back into future rates through excitation kernels. Branching representations decompose streams into immigrants arriving exogenously and offspring triggered by ancestors with kernel shaped delays. Epidemic type aftershock sequences in seismology calibrate branching ratios below one for stationarity, with productivity laws linking main shock magnitudes to offspring counts. Financial order arrivals cluster through self excitation after news shocks, intensity models capturing burstiness Poisson assumptions miss. Estimation likelihoods integrate conditional intensities whose histories decay exponentially, enabling recursive real time filtering.

Marked processes attach attributes to events with Palm duality organizing conditioning on an event at a point. Marks independent of locations split streams by category through thinning generalized to mark distributions, while dependent marks couple attributes to intensity fields. Campbell's theorem equates expected sums over points to integrals against intensity measures, legitimizing Monte Carlo identities and moment calculations for spatial statistics. Palm distributions describe the process seen from a typical event rather than time origin, the correct sampling frame for insurance claims and network packets where size biased selection distorts naive averages.

Students should construct Poisson processes through exponential interarrivals and independent increments. Students should apply thinning and superposition preserving Poisson character under operations. Students should transform inhomogeneous rates through compensator time rescaling. Students should decompose Hawkes streams into immigrant and offspring branching components. Students should explain Palm conditioning describing processes seen from typical events.

Students should check that interarrival memorylessness holds empirically. Students should verify that thinned streams retain Poisson counts at reduced rates. Students should confirm that conditional event positions distribute uniformly given totals. Students should recheck compensator integrals matching expected counts. Students should examine kernel decay estimating excitation branching ratios. Students should test whether superposition rates add under independence. Students should sanity check intensity likelihoods against held out event sequences.

Students should apply these mechanisms to network intrusion arrival modeling. They should separate exogenous attack waves from self excited follow on bursts. They should verify predictions against intensity forecasts on validation windows. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram thinning a Poisson stream into marked subprocesses. They should calculate compensator integrals for stated rate functions. Finally, they should explain why memoryless interarrivals force Poisson structure.

## Key ideas

- Independent Poisson increments equal exponential interarrival memorylessness.
- Thinning and superposition preserve Poisson character.
- Compensators govern inhomogeneous rates through time rescaling.
- Cox processes randomize intensities through latent fields.
- Hawkes branching separates immigrants from triggered offspring.
