# Primality Testing and Certificates

## Overview

Deciding primality for giant integers needs clever tests because factoring is hard but compositeness witnesses are easy. This lesson covers Fermat pseudoprimes, Miller-Rabin rounds, AKS concepts, and primality certificates. Practical cryptography relies on these probabilistic guarantees with negligible error.

## Fermat and Miller-Rabin

Fermat's little theorem says a^(p-1) congruent one mod p for primes p not dividing a. Composites usually fail for some bases a, but Carmichael numbers fool all bases coprime to them. Miller-Rabin strengthens using square root of one being plus or minus one modulo primes. Strong liars are rarer, and repeated random rounds drive error below any threshold.

Deterministic Miller-Rabin for 64-bit integers suffices with known base sets. Below 2^64, testing twelve specific bases proves primality. AKS (2002) gave polynomial deterministic primality in input digits theoretically. ECPP and Pratt certificates produce verifiable proofs checkable quickly.

## Certificates and Sizes

Pratt trees certify primes using primitive root orders and recursive factor certificates. N-1 factoring smoothness controls certificate lengths. Lucas sequences extend tests to algebraic structures. Lucas probable prime tests combined with Miller-Rabin form BPSW, with no known counterexamples.

- Compositeness witnesses verify composites instantly.
- Fermat tests fail Carmichael composite numbers.
- Miller-Rabin square roots strengthen liars detection.
- Random rounds shrink error exponentially fast.
- Deterministic bases cover bounded integer ranges.
- AKS proved polynomial primality theoretically.
- Certificates make primality publicly verifiable.

Lucas tests have sequences worth introducing. Lucas probable prime tests algebraic companions Miller-Rabin strengthen. Baillie-PSW combines Miller-Rabin Lucas no counterexamples known. Lucas certificates primality proof chains primitive roots recursive. Pocklington criteria partial factorizations N minus one smooth factors exploit. Students should apply Lucas sequences probable primality verifications in examples.

Pseudoprime records have magnitudes worth appreciating. Strong pseudoprimes bases grow rare large counterexamples hunted. Carmichael numbers density grows sparse below bounds. Prime gaps records maximal intervals verified sieve searches. Prime counting pi(x) billion scales computations Meissel-Lehmer. Students should compare pseudoprime abundances against prime densities in examples.

Students should check witnesses bases Fermat failures expose composites. Students should verify strong tests square root sequences track. Students should confirm liars sets bases passing composites. Students should recheck rounds error probabilities exponentially shrink. Students should examine deterministic bases ranges sixty-four-bit cover. Students should test certificates primitive root orders verify. Students should verify AKS polynomial digit complexities theoretical. Students should check Carmichael universality coprime bases Korselt criteria. Students should confirm probabilistic confidence rounds needed bounds. Students should sanity-check primality through independent base trials.

Students should recheck tests through witness liar classifications. Students should verify Miller-Rabin through squaring sequence listings. Students should examine Fermat through exponent congruence computations. Students should test rounds through error probability calculations. Students should confirm certificates through order divisibility checks. Students should check deterministic sets ranges verified tables. Students should verify pseudoprimes through Korselt squarefree conditions. Students should sanity-check composites through witness exhibition bases.

Students should recheck primality through witness certificate audits. Students should verify Fermat Miller-Rabin through exponent sequence computations. Students should examine liar densities through base trial listings. Students should test rounds through probabilistic error bounds. Students should confirm deterministic coverage through range tables. Students should sanity-check certificates through recursive order verifications.

Prime proving software has methods worth surveying. Primo ECPP certificates recursive elliptic curve chains construct. Pocklington primality partial N minus one factorizations leverage. Brillhart-Lehmer-Selfridge combined tests practical verification suites. Proving records thousand-digit primes certificates publish routinely. Students should survey proving methods comparing certificate sizes in examples.

Students should recheck strong liar square sequence listings. Students should verify deterministic bases tables ranges cover. Students should examine certificates primitive root order chains. Students should test pseudoprime Korselt criteria squarefree conditions. Students should sanity-check witnesses bases expose composites decisively.

## Key ideas

For practice, test 341 modulo bases 2 and 3 by Fermat. Show 341 fools base 2 but not base 3. Run one Miller-Rabin round writing 341 minus one factorization. List strong liars below 100. Explain why 561 is Carmichael and fools every coprime base.

Later cryptography lessons deploy these tests generating primes. Students going deeper meet quadratic reciprocity primality criteria next.
