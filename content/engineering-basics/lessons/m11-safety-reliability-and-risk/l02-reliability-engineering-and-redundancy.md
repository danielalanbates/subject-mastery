# Reliability Engineering and Redundancy

On July nineteenth, 1989, United Airlines Flight two thirty-two, a DC-10, was cruising over Iowa when the fan disk in its tail-mounted engine broke apart. The airliner had three separate hydraulic systems, so that losing one or even two would still leave the crew able to steer. Fragments from the engine cut the lines of all three, because all three passed through the same part of the tail. The crew steered with engine power alone and crash-landed at Sioux City, and more than half of those on board survived. Three backups had failed from one cause. What does redundancy actually buy, and when does it buy nothing?

Reliability is the probability that something does its job, for a stated time or on a stated demand, under stated conditions. When a system needs every one of its parts to work, the parts are in series for reliability, and their probabilities multiply. A chain of parts that are each ninety-nine percent reliable becomes less reliable with every link added. When a system works if any one of several parts works, the parts are in parallel. Then it fails only if all of them fail, so you multiply the failure probabilities instead, and subtract the result from one. This is the same multiplication rule taught in the Statistics lesson Independence, Multiplication, and Tree Diagrams, and it carries the same condition: the events must be independent.

That condition is the whole story of Flight two thirty-two. A common cause failure is one event that defeats several supposedly independent parts at once, such as a single fire, flood, power loss, software fault or maintenance error. Engineers fight it with separation, routing backups along different paths, and diversity, using backups of a different kind that cannot fail in the same way.

Here is the worked case, a made-up fire pump system for a warehouse. On each demand, an electric fire pump starts and runs with probability ninety-five hundredths. The grid supply it depends on is available with probability ninety-nine hundredths.

Step one, one pump train. Pump and power are in series, so the reliability is ninety-five hundredths times ninety-nine hundredths, which is ninety-four point zero five percent. About sixty demands in every thousand would find no water pressure.

Step two, two pumps with fully independent power supplies. Each train fails with probability five point nine five percent. Both fail together with that number squared, about thirty-five ten-thousandths. Reliability rises to about ninety-nine point six five percent, roughly three or four failures per thousand demands.

Step three, two pumps that share the same grid supply. Now the grid is a common cause. The system works only if the grid is up, and then if at least one pump starts. That is ninety-nine hundredths times one minus five hundredths squared, about ninety-eight point seven five percent, or about twelve failures per thousand. Most of the benefit of the second pump has gone, because the grid failure takes out both.

Step four, diversity. Replace the second electric pump with a diesel pump that starts with probability ninety hundredths and needs no grid. The system fails only if the electric train and the diesel both fail: five point nine five percent times ten percent, about six in a thousand. A less reliable but different backup beats a more reliable identical one on a shared supply.

Reliability over time works differently. Many parts are rated by mean time between failures. For parts with a steady random failure rate, the chance of surviving a time equals the mathematical constant e raised to minus that time divided by the mean time between failures. A controller with a rating of fifty thousand hours survives one year, eight thousand seven hundred sixty hours, with a probability of about eighty-four percent, and only about thirty-seven percent survive as long as the rating itself. Real parts also fail more often when new and again when worn out, the pattern called the bathtub curve.

Here is the usual mistake. Teams multiply failure probabilities as if backups were independent when they share a power supply, a location, a software version or a maintenance crew. The arithmetic then promises far more safety than the system can deliver, often several times more, as the shared grid showed.

Now a check. The warehouse owner proposes a third identical electric pump on the same shared grid. What does the system reliability become? Answer before going on. About ninety-nine percent: ninety-nine hundredths times one minus five hundredths cubed, which is barely better than two pumps. The grid limits the system to its own ninety-nine percent no matter how many pumps share it.

Redundancy also needs testing. A backup that has failed silently gives no protection, so standby pumps are run on a schedule. The hidden-failure problem connects to Verification and System Testing, which showed how a system that is never tested as a whole can hide a fault until it matters. The same logic applies to alarms, spare parts and emergency generators.

You can now combine reliabilities in series and parallel, spot a common cause, and explain why a diverse backup can beat a duplicate.

## Key ideas
- Reliability is the probability of performing a function for a stated time or demand under stated conditions.
- Reliabilities of parts in series multiply, while for parallel parts the failure probabilities multiply.
- Parallel redundancy helps only if the backups are independent, so a shared cause such as one power supply can defeat them all.
- Separation and diversity protect against common cause failure, and a different kind of backup can beat a more reliable identical one.
- For a steady random failure rate, only about thirty-seven percent of parts survive to their mean time between failures.
