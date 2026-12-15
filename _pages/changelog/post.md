---
title: Post processor changelog
permalink: /changelog/post/
---

## [0.1.0] - 2026-12-07

### Added

- #209 post: an execution's part translation and extra thickness (PDM PXO PYO PCSG) from the plan's execution block on the PARAMETRI line; tool booking, deflectors, brushes, ECS, sharp-corner delay and the other center's wake-up in the translation, each fed by its plan decision or model field
- #283 post: a tool reach refusal names the tooling it was decided from - the plan's toolingFrom (XNC's database, the machine's data files, the import's copy and why), so a wrong source is told from a missing tool
- #126 post and grammar-validate tilted/5-axis drilling
- #176 continuous (simultaneous) 5-axis milling on the TCPM path
- #174 gantry carriage sync frees the shared X so the router mills on the engine
- #125 3+2 tilted work-plane orientation for milling
- #123 clean emitter polish - fixed-decimal coordinates, real feed, move dedup
- #20 three-axis router heads
- #18 side and tilted saw cuts
- #19 tilted milling (3+2) orientations
- #17 horizontal boring - GSELTH/TH, side approach, bore axis geometry, GSIC exit, following AttivaTH
- #5 saw cut module (saw-cut.cps)
- #6 arcs as G4/G5 radius form in milling
- #4 dispatch drilling in the working centre
- #3 vertical boring module (drilling.cps)

### Fixed

- #181 post: a radius compensation switched on or off on a move shorter than the tool's radius refused, naming the operation, the move, its length and the radius - the controller stops on it (ING 715); Fusion's 2D Milling family samples hit it on their lead-in
- #208 post: probing, inspection and additive deposition operations refused by what they are (their Fusion strategy) before anything else - naming the operation and that the XNC has no such cycle - instead of a spindle-speed error or rapid plunges posted as drill holes
- #217 post: the translation starts a TP operation as the controller's tooling expects - ANC=<C> PAN UT=0 ST1="<machine tool>" L=GPREPTP and the deflector call L=GSPECDEFL, in place of G85 with an unnamed tool (G85 is the controller's rotary normalization / boring cycle); the first emitter feature moved into the one writer
- #252 post: drilling - the new-Z drill selection numbered with its feeds, the spindle off written once per boring
- #241 post: milling - a five-axis TCP routing without the new Z management refused instead of a mid-stream program end, the solid head reads the work's Z management, the second spindle's angle its own
- #249 post: saw closing keeps the last speed through its holder, a strip compared with a tolerance
- #324 post: the emitter path's heights from the panel top - the top written Z=-LPZ
- #289 post: an operation without its own hood position posted WF(PRWL+1)=undefined - an unset operation property takes its definition's default
- #287 post: no origins set in the post step - Worktable tooling's (the plan), X/Y always from the panel corner at the origin; the origins list and X/Y reference properties gone
- #285 post: no program-wide hood position - each router operation posts its own (the operation property hoodPosition, operation scope only)
- #272 clean post: emit on centre 5 (Rover C standard head) - centre 1 fails controller error 1 on the machine
- #247 clean stack: drilling/saw/edge emitters emit GINFO with no preceding GSELT -> ING 205 (#137)
- #220 route 5-axis/tilted operations to the five-axis head's centre and TP (fixes ING 198)
- #154 route each operation to its real machining centre, not a step-index heuristic
- #12 vertical boring geometry and wake order wrong vs real bSolid output
