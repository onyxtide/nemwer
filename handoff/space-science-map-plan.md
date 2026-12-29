# Space science: plan of the map, 56 units

A draft, written down when the work stopped. No unit file exists yet, and `nemwer check` has never seen this plan. The ids, levels and needs are proposals. The summaries were written from a general plan and **not compared with a source**, so check each one before it goes into a map file. The animal stories were compared with their sources, except where a line says otherwise.

How to read it:

- Each concept has the level of its unit, unless it says otherwise. "Needs" lists only direct needs. An id without a slash belongs to this subject.
- Foundations units need nothing from other subjects. Use `related` there.
- "Record" is a file in `sources/records/`. The animal's `model` id comes first.
- Every unit also needs a `summary`, short lesson titles, lesson goals and a checkpoint named `<unit>-checkpoint`. Those are not written yet.

## Foundations

### 1 `our-place-in-space` Our place in space
Question: How long would you travel to reach the edge of the Solar System?
Animal: `arctic-tern`, record `bas-arctic-tern-migration`. An Arctic tern flies more than 70,000 km a year, from pole to pole and back. Over its lifetime that equals three trips to the Moon and back.
- `solar-system-members`: the Sun, eight planets, their moons and countless small bodies, held together by gravity
- `rocky-and-giant-planets`: four small rocky planets close to the Sun, four giants of gas and ice far out
- `astronomical-unit`: 150 million km, or about eight minutes for light, is the yardstick
- `scale-of-the-solar-system`: shrink the Sun to a football, and the Earth is a pinhead about 24 metres away
- `what-is-a-planet`: circles the Sun, is round under its own gravity, has cleared its path

Lessons: one for each concept, in this order. Sources: `openstax-astronomy-older`, `nasa-science-solar-system`, `quarles-astrobiology`

### 2 `the-turning-sky` The turning sky
Question: Why is it winter in one half of the world while it is summer in the other?
Animal: `indigo-bunting`, record `emlen-celestial-rotation`. Young indigo buntings that grew up under a turning planetarium sky took their direction from the axis it turned about, even when that axis was a false one.
- `day-and-night`; `earths-year`; `seasons` (needs both); `moon-phases`; `eclipses` (needs moon-phases); `wandering-planets`, alias retrograde-motion (needs earths-year)

Lessons: day-and-night with earths-year, then one each. Sources: `openstax-astronomy-older`, `creighton-survey-astronomy`, `astroedu-activities`

### 3 `falling-around-the-earth` Falling around the Earth
Question: Why do astronauts float, when gravity on board is nearly as strong as on the ground?
Animal: `cross-spider`, record `nasa-animals-in-space`. In July 1973 two cross spiders, Anita and Arabella, were launched on Skylab 3. In weightlessness they managed to spin webs.
- `orbit-as-free-fall`: falls all the time, but sideways so fast that the ground curves away
- `weightlessness`: things float because they fall together with the craft
- `orbital-speed`: the closer the orbit, the faster, about 28,000 km/h near the Earth
- `elliptical-orbits`: most orbits are stretched circles, fastest at the closest point
- `satellite-orbits`, alias geostationary-orbit: low orbits for sharp pictures, 36,000 km up to stay above one place on the equator

Lessons: one each. Sources: `doody-basics-space-flight`, `openstax-astronomy-older`

### 4 `how-rockets-fly` How rockets fly
Question: What does a rocket push against in empty space?
Animal: `nautilus`, record `neil-chambered-nautilus`. The chambered nautilus swims by jet, squirting water one way and moving the other. At best about three quarters of its effort goes into moving.
- `rocket-thrust`; `propellants` (fuel and oxygen both come along, no recipes); `exhaust-speed`; `rocket-staging`; `reusable-rockets`; `getting-to-orbit` (needs orbit-as-free-fall)

Lessons: thrust; propellants with exhaust-speed; staging with reusable-rockets; getting-to-orbit. Sources: `niemeyer-rocket-propulsion-notes`, `soler-fundamentals-aerospace-engineering`, `doody-basics-space-flight`

### 5 `the-moon-up-close` The Moon up close
Question: What are the dark patches on the Moon, and how did the Moon get there?
Animal: `bald-eagle`, record `collectspace-apollo-patches`. The badge of Apollo 11 shows a bald eagle landing on the Moon. The olive branch was in its beak at first. NASA found the bare claws too hostile, so the branch moved there.
- `lunar-highlands-and-maria`; `impact-craters`; `regolith` (needs impact-craters); `one-side-of-the-moon`; `origin-of-the-moon`; `lunar-ice` (needs impact-craters)

Lessons: highlands; craters with regolith; one side; origin; ice. Sources: `openstax-astronomy-older`, `nunn-lunar-seismology`, `schorghofer-water-airless-bodies`, `borg-chronology-moon-formation`

### 6 `rocky-planets` The rocky planets
Question: Why did four rocky siblings turn out so different?
Animal: `nine-banded-armadillo`, record `ballouz-developmental-stochasticity`. Armadillos are born as four young with the same genes. Even so, the four differ, because chance in early life leaves its mark.
- `mercury`; `venus`; `greenhouse-effect` (title it "The greenhouse effect on planets"); `mars`; `active-and-dead-worlds` (large worlds keep their heat longer)

Lessons: mercury; venus with greenhouse-effect; mars; active worlds. Sources: `titov-clouds-hazes-venus`, `taylor-venus`, `martinez-martian-near-surface-climate`, `benkhoff-bepicolombo`

### 7 `giants-and-their-rings` Giants and their rings
Question: What would you stand on if you landed on Jupiter?
Animal: `sheepdog`, record `whitt-saturns-rings`. A sheepdog keeps its flock in line. Two small moons, Prometheus and Pandora, do the same for Saturn's narrow F ring with their gravity.
- `gas-giants`; `ice-giants`; `storms-and-bands`; `planetary-rings` (needs orbit-as-free-fall); `giant-planet-moons`

Lessons: gas with ice giants; storms; rings; moons. Sources: `helled-uranus-neptune`, `ingersoll-cassini-saturn`, `read-jupiter-saturn-weather`

### 8 `asteroids-and-comets` Asteroids and comets
Question: Could a rock from space hit us, and would we see it coming?
Animal: `grey-heron`, record `nasa-bennu-features`. In ancient Egypt, Bennu was usually drawn as a grey heron. A boy of nine, Michael Puzio, gave the name to an asteroid, because the spacecraft's arm and panels looked like the bird's neck and wings.
- `asteroids`; `comets`; `meteors-and-meteorites`; `dwarf-planets` (needs what-is-a-planet); `impact-hazard` (needs asteroids; the DART test of 2022)

Lessons: one each. Sources: `snodgrass-main-belt-comets`, `keller-cometary-nuclei`

### 9 `our-star-the-sun` Our star, the Sun
Question: Why does the Sun get spots, and why do they come and go?
Animal: `brown-bear`, record `daxecker-rosa-ursina`. Christoph Scheiner's book on the Sun has three bears on its title page. The top one holds a sheet of paper on which a ray of light draws the Sun with its spots.
- `layers-of-the-sun`; `sunspots`; `solar-cycle` (needs sunspots); `solar-eruptions` (needs sunspots)

Lessons: one each. Sources: `hathaway-solar-cycle`, `heideman-suns-magnetic-field`, `christensen-dalsgaard-solar-structure-evolution`, `benz-flare-observations`

### 10 `northern-lights` Northern lights
Question: What do the northern lights have to do with the Sun?
Animal: `herring`, record `irf-aurora-history`. An old Swedish name for the northern lights is sillblixt, herring flash. People thought the lights were a reflection of great shoals of herring in the sea.
- `solar-wind`; `earths-magnetic-shield` (needs solar-wind); `aurora` (needs earths-magnetic-shield); `space-weather-basics`

Lessons: one each. Sources: `noaa-space-weather`, `lanzerotti-space-weather-history`, `singh-space-weather-review`

### 11 `robots-on-other-worlds` Robots on other worlds
Question: How do you drive a car on Mars when every answer takes minutes to arrive?
Animal: `mole`, record `nasa-insight-mole`. The mole was a 40 cm digging probe that InSight set down on Mars to measure its heat. It needed three metres, but the soil clumped, its grip was lost, and it stayed near the surface.
- `kinds-of-spacecraft`; `signal-delay` (3 to 22 minutes to Mars, one way); `power-in-space`; `landing-on-other-worlds`; `sample-return`

Lessons: one each. Sources: `doody-basics-space-flight`, `tsiotras-spacecraft-mounted-robotics`, `spohn-insight-mole`

### 12 `living-in-space` Living in space
Question: What happens to your body when up and down disappear?
Animal: `squirrel-monkey`, record `nasa-animals-in-space`. Baker, a squirrel monkey, rode a rocket to about 480 km on 28 May 1959, came back unharmed, and lived to be 27.
- `life-in-microgravity` (needs weightlessness); `bone-and-muscle-loss`; `life-support`; `spacesuits` (needs life-support); `space-radiation`

Lessons: microgravity; bone and muscle; life-support with spacesuits; radiation. Sources: `miller-hazards-spaceflight`, `werneth-space-radiation`, `rehnberg-heart-in-space`, `juhl-microgravity-musculoskeletal`, `krittanawong-human-health-space`

### 13 `the-search-for-life` The search for life
Question: Where else could something be alive, and how would we notice?
Animal: `devil-worm`, record `borgonie-nematoda-deep-subsurface`. In water 0.9 to 3.6 km down in South African mines, researchers found living roundworms. One was new to science and was named Halicephalobus mephisto.
- `ingredients-for-life`; `extremophiles` (needs ingredients-for-life); `habitable-zone`; `biosignatures` (needs ingredients-for-life); `drake-equation`

Lessons: ingredients with extremophiles; then one each. Biology teaches what life is, so link to `biology/signs-of-life`. Sources: `astrobiology-primer-3`, `quarles-astrobiology`, `wang-extreme-bacteria`, `macey-hunting-life-mars`

## Core

### 14 `keplers-orbits` Kepler's orbits
Question: How could anyone work out the shape of orbits without leaving the ground?
Animal: `elk`, record `dreyer-tycho-brahe`, page 210. Tycho Brahe once had an elk. He wrote that it walked up the stairs of a castle, drank much strong beer, lost its footing on the way down, broke its leg and died.
- `keplers-first-law` (needs elliptical-orbits, mathematics/ellipses)
- `keplers-second-law` (needs keplers-first-law, physics/conservation-of-angular-momentum)
- `keplers-third-law` (needs keplers-first-law, physics/universal-gravitation, mathematics/powers)
- `orbital-energy`, alias vis-viva (needs keplers-first-law, physics/gravitational-potential, physics/kinetic-energy)
- `escape-velocity` (needs orbital-energy)
- `two-body-problem`, alias barycentre (needs keplers-third-law, physics/centre-of-mass)

Lessons: first with second law; third law; energy with escape; two bodies. Source: `weber-orbital-mechanics-astrodynamics`

### 15 `the-rocket-equation` The rocket equation
Question: Why is a rocket on the pad almost all propellant?
Animal: `bar-tailed-godwit`, record `piersma-physiomorphic-transformation`. Godwits fly from Alaska to New Zealand without a stop. Before they leave, their digestive organs shrink, and more than half of the flying bird is fat.
- `rocket-equation` (needs rocket-thrust, physics/conservation-of-momentum, mathematics/logarithms)
- `specific-impulse` (needs exhaust-speed)
- `mass-ratio-and-staging` (needs rocket-equation, rocket-staging)
- `nozzle-flow` (needs exhaust-speed, engineering/converging-diverging-nozzle)
- `ascent-losses` (needs getting-to-orbit, physics/drag-force)

Lessons: equation with specific impulse; staging; nozzle; losses. Sources: `niemeyer-rocket-propulsion-notes`, `soler-fundamentals-aerospace-engineering`

### 16 `changing-orbits` Changing orbits
Question: Why do you sometimes have to slow down to catch up in orbit?
Animal: `dragonfly`, record `olberg-dragonfly-interception`. A dragonfly doesn't chase its prey from behind. It flies straight to the point where the two will meet.
- `delta-v` (needs rocket-equation); `hohmann-transfer` (needs delta-v, orbital-energy, keplers-third-law); `plane-change` (needs delta-v, mathematics/vectors); `orbital-rendezvous` (needs hohmann-transfer); `relative-motion-in-orbit` (needs orbital-rendezvous)

Lessons: one each, rendezvous with relative motion. Source: `weber-orbital-mechanics-astrodynamics`

### 17 `to-other-planets` To other planets
Question: How can a spacecraft gain speed from a planet without burning anything?
Animal: `steppe-tortoise`, record `siddiqi-beyond-earth`, entry Zond 5. In September 1968 two steppe tortoises flew round the Moon and back on Zond 5, the first successful trip of this kind, and survived it.
- `sphere-of-influence`, alias patched-conics (needs two-body-problem); `hyperbolic-orbits` (needs escape-velocity, mathematics/conic-sections); `launch-windows` (needs hohmann-transfer; Mars about every 26 months); `gravity-assist` (needs hyperbolic-orbits, sphere-of-influence, physics/relative-velocity); `orbit-insertion`, alias aerobraking (needs hyperbolic-orbits, delta-v)

Lessons: sphere with hyperbolas; then one each. Sources: `weber-orbital-mechanics-astrodynamics`, `doody-basics-space-flight`

### 18 `arriving-safely` Arriving safely
Question: Why is a blunt shield better than a sharp nose when you come back from space?
Animal: `strelka` (name Strelka), record `nasa-animals-in-space`. On 19 August 1960 the dogs Strelka and Belka were launched into space. Strelka later had six puppies, and one was given to the children of US president John F. Kennedy.
- `atmospheric-entry` (needs orbital-energy, physics/drag-force); `blunt-shapes` (needs atmospheric-entry, physics/shock-wave); `heat-shields`, alias ablation (needs atmospheric-entry); `parachutes-and-powered-landing` (needs landing-on-other-worlds, physics/drag-force); `airless-landing` (needs delta-v, ascent-losses)

Lessons: entry with blunt shapes; then one each. Sources: `mansour-ablative-thermal-protection`, `doody-basics-space-flight`. Still wanted: NASA SP-2011-593, Coming Home, on re-entry

### 19 `anatomy-of-a-spacecraft` Anatomy of a spacecraft
Question: How do you keep a machine alive for years where nobody can repair it?
Animal: `northern-flicker`, record `nasa-sts-70`. In 1995 northern flickers, a kind of woodpecker, poked about 200 holes into the foam of the space shuttle's tank. The shuttle went back to its hall, and the launch moved to July.
- `spacecraft-power` (needs power-in-space); `thermal-control` (needs physics/thermal-radiation; related engineering/heat-pipe); `spacecraft-structure` (related engineering/stress, engineering/strain); `space-environment` (needs space-radiation); `onboard-computers` (needs space-radiation; related engineering/redundancy, mathematics/error-correcting-codes); `pointing-a-spacecraft`

Lessons: power; thermal; structure with environment; computers; pointing. Sources: `nasa-small-spacecraft-technology`, `doody-basics-space-flight`, `ambrosi-european-rtgs`, `tachikawa-passive-thermal-control`

### 20 `finding-your-way` Finding your way
Question: How does your phone know where you are, and what does Einstein have to do with it?
Animal: `wapiti`, record `craighead-radiotracking-elk`. In April 1970 a wapiti in Wyoming carried a collar that answered a satellite. It was the first animal on the Earth's surface to be tracked by satellite.
- `trilateration` (needs mathematics/coordinates, mathematics/circles); `satellite-clocks` (needs trilateration, physics/speed-of-light); `relativity-in-navigation` (needs satellite-clocks, physics/time-dilation, physics/gravitational-time-dilation); `navigation-errors` (needs satellite-clocks); `doppler-positioning` (needs physics/doppler-effect)

Lessons: one each. Source: `hein-satellite-navigation`

### 21 `reading-worlds-from-orbit` Reading worlds from orbit
Question: How can you tell what a rock is made of from hundreds of kilometres away?
Animal: `wombat`, record `francis-wombats-from-space`. In 1976 the geographer Ernst Löffler saw pale round patches in satellite pictures of Australia's Nullarbor Plain. They were bare ground around the burrows of wombats, animals too small to be seen from orbit.
- `orbital-imaging` (needs physics/resolution-limit); `reflectance-spectroscopy` (needs physics/electromagnetic-spectrum, quantum-mechanics/emission-and-absorption); `thermal-infrared-mapping`, alias thermal-inertia (needs physics/thermal-radiation, physics/heat-capacity); `planetary-radar` (needs physics/reflection); `laser-altimetry` (needs physics/speed-of-light); `gravity-mapping` (needs physics/gravitational-field, physics/doppler-effect)

Lessons: one each, radar with laser. Sources: `christensen-osiris-rex-thermal`, `thomas-bepicolombo-laser-altimeter`, `genova-geodesy-bepicolombo`, `blankenship-radar-europa`

### 22 `faces-of-worlds` The faces of worlds
Question: How do you read the age of a landscape that nobody has ever walked on?
Animal: `triceratops`, record `yale-last-dinosaur` (paper: `lyson-dinosaur-extinction-gap`). The horn of a horned dinosaur, probably a Triceratops, lay only 13 cm below the layer that marks the great impact in the rocks of Montana.
- `crater-formation` (needs impact-craters, physics/kinetic-energy, physics/shock-wave; related biology/mass-extinction); `crater-counting` (needs crater-formation, physics/radiometric-dating); `planetary-volcanism` and `planetary-tectonics` (need active-and-dead-worlds); `wind-and-water` (needs mars)

Lessons: formation; counting; volcanism with tectonics; wind and water. Sources: `mangold-mars`, `herrick-resurfacing-venus`

### 23 `inside-planets` Inside planets
Question: How can we know what is inside a planet that nobody can drill into?
Animal: `fin-whale`, record `kuna-fin-whale-seismic`. Seismometers on the sea floor record the songs of fin whales. Researchers used the songs to see into the crust below.
- `planet-density` (needs keplers-third-law, physics/density); `differentiation` (needs planet-density); `pressure-inside-planets` (needs physics/hydrostatic-pressure); `moment-of-inertia-factor` (needs planet-density, physics/moment-of-inertia, physics/precession); `planetary-seismology` (needs physics/wave, physics/refraction); `planetary-heat` (needs active-and-dead-worlds, physics/radioactivity); `planetary-dynamo` (needs differentiation, physics/electromagnetic-induction, physics/convection, physics/coriolis-effect)

Lessons: density with differentiation; pressure with moment of inertia; seismology; heat; dynamo. Sources: `lognonne-mars-seismology`, `nunn-lunar-seismology`, `lourenco-rocky-planets-heat-engines`

### 24 `air-and-climate` Air and climate
Question: Why is it cold on a mountain top, although it is closer to the Sun?
Animal: `bar-headed-goose`, record `hawkes-bar-headed-geese`. Bar-headed geese cross the Himalaya. They climb 4,000 to 6,000 metres in seven to eight hours.
- `equilibrium-temperature` (needs physics/thermal-radiation, quantum-mechanics/blackbody-radiation); `greenhouse-model` (needs equilibrium-temperature, greenhouse-effect); `scale-height` (needs physics/barometric-formula, mathematics/exponential-function); `temperature-profile` (needs scale-height, physics/convection; related chemistry/ozone-layer); `atmospheric-circulation` (needs physics/convection, physics/coriolis-effect); `clouds-on-other-worlds` (needs temperature-profile; related chemistry/phase-diagram)

Lessons: balance with greenhouse model; height with profile; winds; clouds. Sources: `quarles-astrobiology`, `titov-clouds-hazes-venus`, `limaye-venus-thermal-structure`, `sanchez-lavega-planetary-atmospheres`

### 25 `tides-rings-and-resonance` Tides, rings and resonance
Question: Why are there two high tides a day when there is only one Moon?
Animal: `grunion`, record `cdfw-grunion`. Grunion lay their eggs on the beach on four nights from full and new Moon, after high tide. The eggs hatch about ten days later, with the next high tides.
- `tidal-forces` (needs physics/gravitational-field); `ocean-tides`, alias spring-tide (needs tidal-forces, moon-phases); `tidal-locking` (needs tidal-forces, one-side-of-the-moon); `roche-limit` (needs tidal-forces, planetary-rings); `orbital-resonance` (needs keplers-third-law, physics/resonance); `ring-dynamics` (needs orbital-resonance, planetary-rings); `tidal-heating` (needs tidal-forces, orbital-resonance)

Lessons: forces with sea tides; locking; Roche limit; resonance with rings; heating. Sources: `rhoden-mimas`, `ingersoll-cassini-saturn`, `nimmo-galilean-satellites`

### 26 `how-planets-are-made` How planets are made
Question: How does a cloud of dust become a world you can stand on?
Animal: `black-wheatear`, record `marshall-wheatear-stones`. Before each breeding attempt, male black wheatears carry stones from up to ten metres away. Where nesting places are used again over years, the stones form visible piles.
- `solar-nebula` (needs physics/conservation-of-angular-momentum); `snow-line` (needs solar-nebula); `planetesimals` (needs solar-nebula; related astrophysics/dust-growth, streaming-instability, core-accretion); `giant-impacts` (needs planetesimals, origin-of-the-moon); `order-of-the-planets` (needs snow-line, planetesimals, rocky-and-giant-planets)

Lessons: one each. Sources: `ikoma-formation-giant-planets`, `gabriel-giant-impacts`, `kleine-meteorite-dichotomy`

### 27 `small-worlds` Small worlds
Question: Why does a comet have two tails, and why do they point away from the Sun?
Animal: `comet-moth`, record `wildlife-madagascar-comet-moth`. The comet moth of Madagascar is named after the long tails of its wings, which look like the streaks behind a comet. The spinning tails lure bats away from its body.
- `comet-activity`, alias comet-tails (needs comets, solar-wind); `comet-reservoirs` (needs comets); `asteroid-families` (needs asteroids, reflectance-spectroscopy); `rubble-piles` (needs asteroids, planet-density); `yarkovsky-effect` (needs asteroids, physics/radiation-pressure); `interstellar-objects` (needs comets, hyperbolic-orbits); `planetary-defence` (needs impact-hazard, delta-v)

Lessons: tails with reservoirs; families with rubble piles; Yarkovsky; visitors; defence. Sources: `keller-cometary-nuclei`, `groussin-cometary-nuclei`, `el-maarry-surface-morphology-comets`, `jones-comet-interceptor`, `jewitt-interstellar-interlopers`

### 28 `mars-then-and-now` Mars then and now
Question: If Mars once had rivers, where did all the water go?
Animal: `beagle`, record `nasa-beagle-2`. Beagle 2, a lander that shares its name with a dog, was to touch down on Mars on 25 December 2003 and was never heard from. Pictures from orbit later showed it near its goal, with its panels at least partly open.
- `water-history-of-mars` (needs wind-and-water, crater-counting); `minerals-as-witnesses` (needs reflectance-spectroscopy; related chemistry/silicates); `climate-of-mars-today` (needs mars, seasons, scale-height); `loss-of-the-martian-air` (needs escape-velocity; related chemistry/isotopic-fingerprint); `organics-and-methane` (needs biosignatures; an open question); `martian-interior` (needs planetary-seismology)

Lessons: water with minerals; then one each. Sources: `mangold-mars`, `vasavada-curiosity-rover`, `martinez-martian-near-surface-climate`, `lognonne-mars-seismology`

### 29 `oceans-under-ice` Oceans under ice
Question: How can there be an ocean where sunlight is far too weak to melt ice?
Animal: `icefish`, record `purser-icefish-colony`. Under the ice of the Weddell Sea in Antarctica lies a colony of icefish with about 60 million nests.
- `evidence-for-hidden-oceans` (needs tidal-heating, physics/electromagnetic-induction); `europa` and `enceladus` (need evidence-for-hidden-oceans); `titan`; `ice-shells` (needs tidal-forces); `vents-on-hidden-sea-floors` (needs ingredients-for-life; related marine-biology/chemosynthesis)

Careful with Titan: a paper in Nature of December 2025 (10.1038/s41586-025-09818-x) argues against an ocean there. Only its title was seen, so read it first.
Lessons: evidence; Europa with ice shells; Enceladus with vents; Titan. Sources: `soderlund-ice-covered-oceans`, `vance-europas-habitability`, `roberts-interior-europa`, `pappalardo-europa-clipper`

### 30 `keeping-people-alive` Keeping people alive
Question: Could a crew live for years in a sealed box?
Animal: `pink-shrimp`, record `raymo-world-under-glass`. A glass sphere about three inches wide, sealed for good, held water, air, algae and four tiny pink shrimp. Only light and heat pass through, and such shrimp have lived for up to seven years.
- `closed-loops` (needs life-support; related chemistry/electrolysis); `bioregenerative-life-support` (needs closed-loops); `radiation-shielding` (needs space-radiation); `in-situ-resources` (needs lunar-ice); `planetary-protection` (needs sample-return)

Lessons: one each. Sources: `raihan-life-support-review`, `de-micco-bioregenerative-life-support`, `cilliers-space-resources`, `weislogel-low-g-plumbing`, `coustenis-planetary-protection`, `hedman-cospar-panel-planetary-protection`

## Advanced

### 31 `space-plasmas` Space plasmas
Question: What happens to a gas when its particles feel each other over long distances?
Animal: `starling`, record `cavagna-starling-flocks`. In a flock of starlings, a change in one bird affects all the others, however large the flock is.
- `space-plasma` (needs solar-wind, physics/debye-shielding, physics/plasma-oscillation); `charged-particle-gyration` (needs physics/magnetic-force, physics/centripetal-force); `particle-drifts` (needs charged-particle-gyration); `magnetic-mirror` (needs charged-particle-gyration, physics/adiabatic-invariant); `frozen-in-field` (needs physics/magnetohydrodynamics); `alfven-waves` (needs frozen-in-field)

Lessons: plasma; gyration with drifts; mirror; frozen field with waves. Sources: `koskinen-physics-earths-radiation-belts`, `verscharen-solar-wind`

### 32 `inside-the-sun` Inside the Sun
Question: How can we see inside a star by watching it tremble?
Animal: `great-grey-owl`, record `clark-great-gray-owls`. Snow bends the sound of a vole and shifts the place it seems to come from. A great grey owl gets round this by hovering above before it strikes.
- `solar-energy-transport` (needs layers-of-the-sun, astrophysics/hydrostatic-equilibrium, physics/convection); `helioseismology` (needs physics/normal-modes, physics/refraction); `differential-rotation`, alias tachocline (needs helioseismology); `solar-magnetic-fields` (needs sunspots, frozen-in-field, physics/buoyancy); `solar-dynamo` (needs differential-rotation, frozen-in-field, planetary-dynamo, solar-cycle)

Lessons: one each, magnetic fields with dynamo. Sources: `basu-global-seismology-sun`, `christensen-dalsgaard-solar-structure-evolution`, `hotta-large-scale-solar-flows`, `charbonneau-dynamo-models-solar-cycle`, `fan-magnetic-fields-convection-zone`

### 33 `when-the-sun-erupts` When the Sun erupts
Question: What lets the Sun store energy for days and release it within minutes?
Animal: `click-beetle`, record `bolmin-click-beetles`. A click beetle jumps without its legs. It loads a hinge in its body slowly and lets go of the energy all at once.
- `solar-corona` (needs layers-of-the-sun, frozen-in-field); `magnetic-reconnection` (needs frozen-in-field); `solar-flares` and `coronal-mass-ejections` (need both); `solar-energetic-particles` (needs flares and mass ejections; related astrophysics/cosmic-ray-acceleration)

Lessons: one each. Sources: `benz-flare-observations`, `pontin-magnetic-reconnection`, `green-solar-eruptions`, `desai-solar-energetic-particles`, `kilpua-coronal-mass-ejections`, `temmer-space-weather`

### 34 `wind-from-the-sun` Wind from the Sun
Question: Where does the Sun's domain end?
Animal: `humpback-whale`, record `rogan-golden-record`. Among the greetings on the Golden Record of the two Voyagers, one isn't spoken. A humpback whale sings it, recorded off Bermuda in the winter of 1970.
- `parker-solar-wind` (needs solar-corona, scale-height, solar-wind); `parker-spiral` (needs frozen-in-field, parker-solar-wind); `fast-and-slow-wind` (needs parker-solar-wind, solar-corona); `interplanetary-shocks` (needs coronal-mass-ejections, physics/shock-wave); `heliosphere` (needs parker-solar-wind); `cosmic-ray-modulation` (needs heliosphere, solar-cycle)

Lessons: one each, spiral with fast and slow wind. Sources: `verscharen-solar-wind`, `gombosi-modeling-solar-wind`, `richardson-stream-interaction-regions`, `richardson-outer-heliosphere`, `kleimann-heliosphere-models`, `rankin-cosmic-rays-heliosphere`

### 35 `the-magnetic-shield` The magnetic shield
Question: How does the Earth's magnetic field let in energy from the Sun at all?
Animal: `slingshot-spider`, record `alexander-slingshot-spiders`. The slingshot spider pulls its web into a cone, holds it taut and lets go. The web flings it forwards.
- `magnetopause` (needs earths-magnetic-shield, physics/magnetohydrodynamics); `bow-shock` (needs magnetopause, alfven-waves, physics/shock-wave); `dungey-cycle` (needs magnetic-reconnection, magnetopause); `substorms` (needs dungey-cycle, aurora); `ring-current` (needs particle-drifts, magnetic-mirror, substorms); `radiation-belts`, alias van-allen-belts (needs particle-drifts, magnetic-mirror); `other-magnetospheres` (needs magnetopause, planetary-dynamo)

Lessons: border with shock; cycle; substorms with ring current; belts; other worlds. Sources: `milan-solar-wind-magnetosphere-coupling`, `trattner-reconnection-magnetopause`, `sitnov-magnetotail-activity`, `akasofu-auroral-substorms`, `ganushkina-ring-current`, `baker-radiation-belts`

### 36 `space-weather` Space weather
Question: What would a great solar storm do to a world full of satellites and power lines?
Animal: `lark`, record `green-auroral-storm-1859`. During the great aurora of 1859, larks near New Orleans came out at about one o'clock at night. A newspaper wrote that they took it for day.
- `ionosphere` (needs physics/plasma-oscillation); `swelling-thermosphere` (needs scale-height, physics/drag-force); `induced-currents` (needs ring-current, physics/faradays-law); `radiation-and-satellites` (needs radiation-belts, solar-energetic-particles, onboard-computers); `space-weather-forecasting` (needs coronal-mass-ejections, dungey-cycle); `extreme-solar-storms` (needs space-weather-forecasting)

Lessons: one each, forecasting with extreme storms. Sources: `eastwood-forecasting-magnetosphere`, `temmer-space-weather`, `cliver-extreme-solar-events`, `vasylyev-ionospheric-scintillation`, `abda-geomagnetically-induced-currents-review`, `koskinen-science-space-weather`

### 37 `orbits-in-three-dimensions` Orbits in three dimensions
Question: Which six numbers tell you where a satellite will be tomorrow?
Animal: `sooty-shearwater`, record `shaffer-migratory-shearwaters`. Sooty shearwaters cross the Pacific in a giant figure of eight, about 64,000 km on average.
- `reference-frames-in-space`; `orbital-elements` (needs keplers-first-law, reference-frames-in-space); `state-vectors` (needs orbital-elements, mathematics/cross-product); `keplers-equation` (needs keplers-second-law, mathematics/root-finding); `ground-tracks` (needs orbital-elements, satellite-orbits); `lamberts-problem` (needs keplers-equation, state-vectors, launch-windows)

Lessons: frames with elements; then one each. Source: `weber-orbital-mechanics-astrodynamics`

### 38 `disturbed-orbits` Disturbed orbits
Question: Why does no satellite stay on the orbit it was given?
Animal: `swift`, record `fisher-swift-reentry`, with a link to the page of `kazmierczak-swift-cast` for the name. The space telescope Swift was named after the bird, because it could turn so quickly. On 4 November 2026, almost 22 years after its launch, it re-entered the atmosphere.
- `orbital-perturbations` (needs orbital-elements); `earths-bulge-and-orbits`, alias sun-synchronous-orbit (needs orbital-perturbations, physics/precession); `drag-in-orbit` (needs orbital-perturbations, orbital-energy, physics/drag-force); `sunlight-pressure-on-orbits` (needs orbital-perturbations, physics/radiation-pressure); `station-keeping` (needs orbital-perturbations, delta-v); `space-debris` (needs drag-in-orbit)

Lessons: one each, sunlight with station-keeping. Sources: `weber-orbital-mechanics-astrodynamics`, `bigdeli-space-debris-removal`, `leal-filho-managing-space-debris`, `yang-sun-synchronous-other-planets`

### 39 `three-bodies` Three bodies
Question: Are there places in space where a spacecraft can almost stand still?
Animal: `flamingo`, record `chang-flamingos-one-leg`. A flamingo can stand on one leg with hardly any work of its muscles, because its own weight holds the leg steady.
- `restricted-three-body-problem` (needs two-body-problem, reference-frames-in-space, physics/inertial-force); `lagrange-points` (needs restricted-three-body-problem); `jacobi-constant` (needs restricted-three-body-problem, orbital-energy); `halo-orbits` (needs lagrange-points, station-keeping); `low-energy-transfers` (needs halo-orbits, jacobi-constant, physics/deterministic-chaos)

Lessons: one each. Sources: `weber-orbital-mechanics-astrodynamics`, `bucchioni-near-rectilinear-halo-phasing`. An open source for low-energy transfers is still missing

### 40 `engines-for-deep-space` Engines for deep space
Question: How can a push as light as a sheet of paper reach the asteroids?
Animal: `ballooning-spider`, record `morley-ballooning-spiders`. Some spiders fly on threads of silk. In an electric field they rise when it is switched on and sink when it is switched off.
- `engine-cycles` (needs nozzle-flow); `electric-propulsion`, alias ion-engine (needs specific-impulse, physics/electric-field); `low-thrust-spirals` (needs electric-propulsion, delta-v, orbital-energy); `solar-sails` (needs physics/radiation-pressure); `nuclear-propulsion` (needs specific-impulse, physics/nuclear-fission; look up its current state)

Lessons: one each. Sources: `niemeyer-rocket-propulsion-notes`, `holste-ion-thrusters`, `oreilly-electric-propulsion`, `nasa-small-spacecraft-technology`

### 41 `spinning-spacecraft` Spinning spacecraft
Question: How do you turn around when there is nothing to hold on to?
Animal: `agama-lizard`, record `libby-tail-assisted-pitch`. When an agama lizard slips on a jump, it swings its tail, which takes up the turning motion and keeps the body steady.
- `attitude-representation` (needs reference-frames-in-space, mathematics/rotations-in-space); `spin-stability` (needs physics/euler-equations-of-rotation, physics/inertia-tensor); `reaction-wheels` (needs pointing-a-spacecraft, physics/conservation-of-angular-momentum); `attitude-sensors` (needs attitude-representation, pointing-a-spacecraft); `attitude-control-loops` (needs reaction-wheels, attitude-sensors, engineering/feedback, engineering/pid-control)

Lessons: one each. Sources: `nasa-small-spacecraft-technology`, `doody-basics-space-flight`, `wilde-free-floating-spacecraft`. No good open textbook on attitude was found

### 42 `whispers-across-space` Whispers across space
Question: How can we hear a transmitter no stronger than a fridge light from beyond all planets?
Animal: `white-bellbird`, record `podos-white-bellbirds`. The white bellbird sings the loudest song measured from any bird. The louder it sings, the shorter the song.
- `link-budget` (needs engineering/antenna-gain, mathematics/logarithmic-scales, mathematics/channel-capacity); `radiometric-tracking` (needs signal-delay, physics/doppler-effect); `radio-occultation` (needs radiometric-tracking, scale-height, physics/refraction); `deep-space-coding` (needs link-budget, mathematics/error-correcting-codes); `optical-communication` (needs link-budget, physics/diffraction)

Lessons: one each. Sources: `doody-basics-space-flight` chapter 18, `mazarico-gravity-radio-science`, `karmous-optical-deep-space`

### 43 `stones-that-tell-time` Stones that tell time
Question: How do you tell the age of the Solar System from a stone in your hand?
Animal: `peregrine-falcon`, record `kohler-falcons-prey`. Hayabusa means peregrine falcon in Japanese. On 5 December 2020 Hayabusa2 brought home more than five grams of the asteroid Ryugu.
- `chondrites` (needs meteors-and-meteorites, solar-nebula); `first-solids`, on the oldest inclusions and chondrules (needs chondrites); `differentiated-meteorites` (needs meteors-and-meteorites, differentiation); `extinct-nuclides` (needs first-solids, physics/decay-law); `meteorite-dichotomy` (needs chondrites, differentiated-meteorites, snow-line); `samples-from-asteroids` (needs sample-return, chondrites)

Lessons: chondrites with first solids; then one each. Sources: `kleine-meteorite-dichotomy`, `davis-short-lived-nuclides`, `marrocchi-chondrules`, `lee-aqueous-alteration-chondrites`, `lodders-elemental-abundances`, `mccubbin-curation-astromaterials`, `chan-organic-contamination-sample-return`

### 44 `planets-as-heat-engines` Planets as heat engines
Question: Why does only the Earth have moving plates?
Animal: `pink-iguana`, record `colosimo-pink-iguana`. The pink land iguana lives on the slopes of a single volcano, Wolf on Isabela Island in the Galápagos. It was first seen in 1986 and described as a species in 2009.
- `mantle-convection` (needs planetary-heat, physics/convection, physics/viscosity); `plate-tectonics`, alias stagnant-lid (needs mantle-convection, planetary-tectonics); `magma-ocean` (needs giant-impacts, differentiation); `isostasy` (needs gravity-mapping, physics/buoyancy); `tidal-response` (needs tidal-forces, moment-of-inertia-factor); `core-crystallisation` (needs planetary-dynamo)

Lessons: one each, isostasy with tidal response. Sources: `lourenco-rocky-planets-heat-engines`, `michaut-stagnant-lids`, `rolf-venus-mantle`

### 45 `the-moon-in-depth` The Moon in depth
Question: Why are the two sides of the Moon so different?
Animal: `jade-rabbit`, record `cnsa-yutu-2`. In Chinese folklore the Moon goddess Chang'e has a white pet, the Jade Rabbit or YuTu. The rover YuTu-2, which landed on the far side in January 2019, carries its name.
- `lunar-magma-ocean`, alias kreep (needs magma-ocean, lunar-highlands-and-maria); `moon-isotope-puzzle` (needs origin-of-the-moon, giant-impacts, chemistry/isotopic-fingerprint); `late-bombardment` (needs crater-counting; debated); `far-side-asymmetry` (needs lunar-magma-ocean, gravity-mapping); `young-lunar-volcanism` (needs planetary-heat, lunar-highlands-and-maria); `lunar-volatiles` (needs lunar-ice)

Lessons: one each, volcanism with volatiles. Sources: `borg-chronology-moon-formation`, `wu-change-5-samples`, `tartese-lunar-samples`, `schorghofer-water-airless-bodies`

### 46 `weather-on-other-worlds` Weather on other worlds
Question: Why does the air of Venus circle the planet about sixty times faster than the ground turns?
Animal: `painted-lady`, record `suchan-painted-lady`. Painted lady butterflies crossed the Atlantic, at least 4,200 km from West Africa to French Guiana, in five to eight days, with help from the trade winds.
- `rossby-number` (needs physics/coriolis-effect); `superrotation` (needs atmospheric-circulation, rossby-number); `banded-jets` (needs rossby-number, storms-and-bands, physics/vorticity, physics/energy-cascade); `storms-of-giants` (needs banded-jets); `dust-storms-on-mars` (needs climate-of-mars-today); `methane-cycle-of-titan` (needs titan)

Lessons: one each, jets with storms. Sources: `imamura-superrotation`, `read-jupiter-saturn-weather`, `fletcher-belt-zone-circulation`, `sanchez-lavega-planetary-atmospheres`, `almatroushi-emirates-mars-mission`

### 47 `changing-climates` Changing climates
Question: Why did Venus overheat while the Earth stayed mild?
Animal: `malleefowl`, record `bush-heritage-malleefowl`. The male malleefowl keeps its nest mound at about 33 °C by adding and removing material. It is thought to test the heat with its beak.
- `runaway-greenhouse` (needs greenhouse-model, venus); `atmospheric-escape` (needs escape-velocity, scale-height, physics/maxwell-boltzmann-distribution); `carbon-silicate-thermostat` (needs greenhouse-model; related biology/carbon-cycle); `snowball-earth` (needs equilibrium-temperature, carbon-silicate-thermostat); `faint-young-sun` (needs greenhouse-model, water-history-of-mars)

Lessons: one each. Sources: `gillmann-atmosphere-venus`, `quarles-astrobiology`, `schlichting-atmosphere-impact-losses`, `salvador-magma-ocean-venus`

### 48 `the-body-without-weight` The body without weight
Question: What does the body do with gravity, and what happens when it is taken away?
Animal: `toadfish`, record `boyle-neural-readaptation`. Four toadfish flew on the space shuttle. On their first day back, the nerves of their balance organs answered three times as strongly as normal. After about 30 hours all was as before.
- `fluid-shift` (needs life-in-microgravity); `bone-remodelling-in-space` and `muscle-loss-in-space` (need bone-and-muscle-loss); `balance-in-weightlessness` (needs life-in-microgravity); `neuro-ocular-syndrome` (needs fluid-shift); `radiation-damage-in-cells` (needs space-radiation, physics/ionising-radiation; related genetics/dna-repair)

Explain the body and give no advice. Lessons: one each, bone with muscle. Sources: `juhl-microgravity-musculoskeletal`, `man-microgravity-bone`, `baran-cardiovascular-system-space`, `lee-neuro-ocular-syndrome`, `roy-oreilly-brain-spaceflight`, `proske-proprioception-weightlessness`, `chancellor-space-radiation-risk`, `patel-red-risks-mars`

### 49 `cradle-of-life` Where life could begin
Question: What did the young Earth have that life needed?
Animal: `pompeii-worm`, record `cary-worms-bask`. The Pompeii worm lives on the chimneys of deep-sea vents. One end of it is regularly in water above 80 °C, and the two ends can differ by 60 °C.
- `hadean-earth` (needs giant-impacts, physics/radiometric-dating); `organics-from-space` (needs chondrites; related biology/prebiotic-chemistry); `settings-for-lifes-origin` (needs hadean-earth, vents-on-hidden-sea-floors); `earliest-traces-of-life` (needs biosignatures, physics/radiometric-dating); `oxygen-and-the-planet` (needs atmospheric-escape; related biology/first-oxygen)

Biology teaches the chemistry of life's origin. This unit stays with the planet. Lessons: one each. Sources: `camprubi-emergence-life`, `vazquez-salazar-prebiotic-chemistry`, `guo-nucleoside-phosphorylation`, `kacar-early-microbial-life`

## Expert

### 50 `are-we-alone` Are we alone?
Question: What evidence would convince you that something out there is alive?
Animal: `bottlenose-dolphin`, record `heilbron-seti-history`. At a meeting in Green Bank in November 1961, scientists talked about life among the stars and about clever dolphins. They called themselves the Order of the Dolphins.
- `judging-biosignatures` (needs biosignatures); `false-signs-of-life` (needs judging-biosignatures, atmospheric-escape); `technosignatures` (needs drake-equation, link-budget); `size-of-the-search` (needs technosignatures); `fermi-paradox` (needs drake-equation, mathematics/bayesian-inference)

Lessons: judging with false signs; technosignatures with the size of the search; Fermi. Sources: `astrobiology-primer-3`, `sheikh-blc1-signal`, `vidal-technosignatures-review` (preprint)

### 51 `how-the-planets-moved` How the planets moved
Question: Did the giant planets once wander, and did they throw a sibling out?
Animal: `ammonite`, record `subaru-ammonite`. A distant small world found by the Subaru Telescope got the nickname Ammonite. Simulations show that its orbit has stayed stable since the early days of the Solar System, like a fossil.
- `chaos-among-the-planets` (needs orbital-resonance, physics/lyapunov-exponent); `nice-model` (needs orbital-resonance, comet-reservoirs, astrophysics/planet-migration); `grand-tack` (needs order-of-the-planets, astrophysics/planet-migration); `detached-orbits`, alias sednoids (needs comet-reservoirs); `planet-nine` (needs detached-orbits)

Lessons: chaos; the two models; detached orbits with Planet Nine. Open reviews for this unit are still missing

### 52 `hearts-of-the-giants` Hearts of the giants
Question: What happens to hydrogen when a whole planet presses on it?
Animal: `mariana-snailfish`, record `wang-mariana-snailfish`. The Mariana snailfish lives below 6,000 metres. Its skin is transparent, and its bones are only partly hardened.
- `metallic-hydrogen` (needs pressure-inside-planets, physics/energy-bands); `dilute-cores` (needs metallic-hydrogen, gravity-mapping); `ring-seismology` (needs ring-dynamics, physics/normal-modes); `depth-of-the-winds` (needs banded-jets, gravity-mapping); `ice-giant-interiors` (needs ice-giants, planetary-dynamo)

Lessons: hydrogen with cores; then one each. Sources: `helled-uranus-neptune`, `ingersoll-cassini-saturn`, `ikoma-formation-giant-planets`, `read-jupiter-saturn-weather`

### 53 `riddles-of-the-sun` Riddles of the Sun
Question: Why is the Sun's outer air hundreds of times hotter than its surface?
Animal: `lorikeet`, record `hartstone-rose-eclipse-zoo`, section 3.2.4. At the peak of the total eclipse of 2017, the lorikeets of a zoo flew all together towards their nest boxes, the only time they acted as one.
- `coronal-heating`, alias nanoflares (needs solar-corona, alfven-waves, magnetic-reconnection); `magnetic-switchbacks` (needs parker-spiral, alfven-waves); `reconnection-onset` (needs magnetic-reconnection); `solar-cycle-prediction` (needs solar-dynamo); `convective-conundrum` (needs differential-rotation)

Lessons: one each. Sources: `pontin-parker-problem`, `badman-properties-switchbacks`, `wyper-switchback-formation`, `drake-reconnection-solar-flares`, `petrovay-solar-cycle-prediction`, `bhowmik-physical-models-solar-cycle`, `raouafi-parker-solar-probe`, `hotta-large-scale-solar-flows`

### 54 `waves-and-particles` Waves and particles
Question: How can radio waves in space turn harmless electrons into dangerous ones?
Animal: `rook`, record `santolik-whistler-mode-waves`, introduction. Radio waves near the Earth can be turned into sound. One kind, the dawn chorus, has been likened to a rookery heard from a distance.
- `vlasov-equation` (needs space-plasma, physics/phase-space, physics/liouvilles-theorem); `whistler-and-chorus-waves` (needs space-plasma, charged-particle-gyration, physics/wave-dispersion); `wave-particle-resonance` (needs whistler-and-chorus-waves, vlasov-equation); `quasi-linear-diffusion` (needs wave-particle-resonance, mathematics/partial-differential-equation); `killer-electrons` (needs radiation-belts, quasi-linear-diffusion); `plasma-turbulence` (needs alfven-waves, physics/energy-cascade); `collisionless-shocks` (needs bow-shock, vlasov-equation)

Lessons: Vlasov; waves; resonance with diffusion; killer electrons; turbulence with shocks. Sources: `koskinen-physics-earths-radiation-belts`, `palmroth-vlasov-methods`, `kanekal-radiation-belts`, `beresnyak-mhd-turbulence`, `narita-plasma-turbulence`, `plaschke-jets-collisionless-shocks`

### 55 `steering-by-numbers` Steering by numbers
Question: How do you steer through a system of moons with only a little propellant?
Animal: `harriss-hawk`, record `brighton-hawks-guidance`. Five Harris's hawks chased an artificial target that dodged. They steered by a mix of two rules that erratic turns don't throw off.
- `orbit-determination` (needs radiometric-tracking, state-vectors, mathematics/least-squares); `orbit-filtering` (needs orbit-determination, engineering/kalman-filter); `trajectory-optimisation` (needs lamberts-problem, delta-v, mathematics/optimal-control); `flyby-tours` (needs gravity-assist, trajectory-optimisation); `powered-descent-guidance` (needs airless-landing, trajectory-optimisation; related mathematics/convexity)

Lessons: one each, determination with filtering. Sources: `ceresoli-error-kalman-orbit-determination`, `morante-low-thrust-optimization`, `malyuta-convex-trajectory`

### 56 `people-on-mars` People on Mars
Question: What still stands between us and a safe journey to Mars and back?
Animal: `thick-toed-gecko`, record `barabanov-geckos-play`. Five geckos spent 30 days in weightlessness aboard Bion-M1. They played with a floating collar that one of them had slipped off.
- `mars-mission-design` (needs launch-windows, in-situ-resources, delta-v); `radiation-risk-models` (needs radiation-damage-in-cells, radiation-shielding); `artificial-gravity` (needs bone-remodelling-in-space, physics/centripetal-force); `isolation-and-teamwork` (needs signal-delay); `martian-dust-and-perchlorate` (needs regolith, climate-of-mars-today); `reproduction-in-space` (needs life-in-microgravity)

Lessons: one each. Sources: `patel-red-risks-mars`, `guo-radiation-surface-mars`, `ho-equivalent-system-mass`, `pagnini-behaviour-deep-space`, `heinz-perchlorates-mars`, `pohlen-lunar-dust`, `jain-reproduction-in-space`
