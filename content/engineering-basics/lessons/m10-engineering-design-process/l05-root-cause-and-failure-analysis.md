# Root Cause and Failure Analysis

Three weeks after a new vibrating screen starts sorting gravel at a made-up quarry, one of the bolts holding its drive bracket snaps. The maintenance crew fits a new bolt the same afternoon, and the machine runs again. A month later, a bolt in the same place snaps again. The first repair fixed the symptom and left the cause untouched. How do engineers find the cause instead of replacing the same part forever?

Failure analysis begins with evidence before opinions. The broken parts are kept, not thrown away, and photographed where they lay. The team records what was running, how long, under what load, and what changed recently. Only then does it ask why. Two disciplines guide the search. The first is to look past the part that broke to the process that let it break. The second is to keep asking why until the answer is something the organization can actually change.

One simple method is the five whys. Each answer becomes the next question, and the chain usually reaches a missing procedure or a design gap within about five steps. Another is the fishbone or cause and effect diagram, which sorts possible causes into families such as people, methods, machines, materials, measurement and environment, so that no family is skipped. Every suspected cause must then be tested against the evidence, and causes that the evidence rules out are crossed off.

Here is the worked case. The bracket joint carries a vibrating load that swings each bolt between zero and twelve thousand newtons, many times a second. The bolts are sixteen millimeters in diameter, with a tensile stress area of about one hundred fifty-seven square millimeters, which is the effective area of the threaded section.

Step one, read the fracture. The broken face shows smooth bands spreading from one point at the root of a thread, with a small rough region where the last piece tore. That pattern is the signature of fatigue, growth of a crack by repeated loading, rather than a single overload. As Stress and Internal Forces explained, the threaded section is the smallest and the most stressed, so that is where cracks begin.

Step two, ask why the swing was too large. If the bolt felt the whole load swing, its stress would swing by twelve thousand newtons divided by one hundred fifty-seven square millimeters, about seventy-six megapascals. The designers had allowed a swing of only fifty megapascals for this example. A properly tightened bolt clamps the parts so hard that the joint itself carries most of the varying load. Suppose, as an example, the bolt feels about a fifth of it. That is about two thousand four hundred newtons, or a swing of about fifteen megapascals, well within the allowance. So the bolt must have lost its clamping force.

Step three, check that. The remaining bolts on the bracket turn with much less torque than they should. A hardness test on the broken bolt matches its marked grade, so a wrong or counterfeit bolt is ruled out.

Step four, ask why the clamping was lost. The joint surfaces were painted, and paint squashes and creeps under load, so the bolts loosened as the paint bedded in. They had also been tightened by feel.

Step five, ask why that was allowed. The installation instructions gave no tightening torque, no ban on paint at the joint, and no check after the first days of running. That is the root cause, and the organization can fix it.

The fixes come in two kinds. Corrective action fixes this machine: strip the paint from the joint faces, fit new bolts, tighten them to a specified torque, and check them after the first days of running. Preventive action stops the problem everywhere: change the instructions, apply them to every similar machine, and add the check to the maintenance schedule. Any work on the screen is done with its power locked out and tagged, so it cannot start while hands are near it. A qualified engineer confirms real bolt sizes and loads against the governing standards.

Here is the usual mistake. Teams fit bigger bolts or blame the fitter and stop there. Bigger bolts tightened by feel on painted faces loosen just the same, and blaming one person leaves the missing instruction in place for the next person.

Now a check. Someone proposes simply switching to a stronger grade of bolt of the same size, tightened the same way. Would that fix the problem? Answer before going on. No. A loose bolt still sees the full swing of about seventy-six megapascals, and the fatigue strength of threads barely rises with the bolt's grade, because cracks start at the sharp thread root whatever the steel. The fix is restoring and keeping the clamping force.

Root cause analysis closes the loop of the design process. Its findings flow back into requirements and test plans, which is why Verification and System Testing insisted on fixing pass criteria in advance and reporting every unit tested.

You can now read a fracture for clues, follow a chain of whys to a process that can be changed, test suspected causes against evidence, and separate corrective from preventive action.

## Key ideas
- Failure analysis preserves the evidence and asks why repeatedly until it reaches a process or design gap that can be changed.
- Fatigue cracks grow from points of high stress, such as thread roots, and leave smooth bands on the fracture surface.
- A properly tightened bolt feels only a small share of a varying load, so lost clamping force can multiply the stress swing several times.
- Corrective action fixes the failed unit, while preventive action changes procedures so the failure cannot recur elsewhere.
- Replacing a part with a bigger or stronger one, or blaming one person, usually leaves the root cause in place.
