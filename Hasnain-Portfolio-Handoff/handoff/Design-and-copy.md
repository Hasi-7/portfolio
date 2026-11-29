# Hasnain Heryani’s portfolio

Motor Test Bench · Design and implementation handoff

## Start here

Build a responsive engineering portfolio for Muhammad Hasnain Heryani. A professor should be able to follow a test from baseline to result. An internship contact should be able to find his role and résumé on the first visit. A hackathon reviewer should be able to get from the work index to CognitiveSense in one click.

### Prompt for the build agent

Use the attached Hasnain-Portfolio-Handoff.zip as the design and content reference. Unzip it and open index.html. Implement the 25 routes in handoff/routes.json using the project’s existing stack. Reuse the supplied copy, assets and CSS tokens. Follow the desktop and mobile reference pages. Make all internal routes, audio, contact links and the printable résumé work. Before delivery, test keyboard navigation, direct URLs, 320 px layouts and every work entry. Return a build or preview for review.

[Open the approved homepage and work index](https://chatgpt.com/library?file_id=libfile_7c95a15fcc988191b4a70d428310e168&account_id=personal)

## Structure and visual system

Home / · All work /work/ · About & contact /about/ and /about/#contact · Résumé /resume/ · 20 detail pages /work/{slug}/ · missing-page response /404.html. Host the last page as the actual 404 response with navigation to the site root.

The homepage opens on the real test drone and motor recording. A pale research band introduces the spacecraft study. The simulated robotic hand closes the page as current work. On the index, give the five categories equal navigational status. Education and awards occupy the sixth grid position. W11 lives under coursework and earlier work.

Use a forest canvas #202B27, warm-white text #FFF3DC and pale lime #E3E994 on the feature. Interior pages use #F7F7EF paper, #EEF0E4 sage panels, #202E27 ink and #264D40 for linked text. Rules are #BFC9BD on paper and #56675E on forest. Use Georgia for display and italic phrases, Arial or Helvetica for body, links and metadata. The restrained type and genuine test evidence carry the racing influence.

Desktop reference 1440 × 900. Content width 1160 px maximum. Outer margins clamp from 20 to 76 px. Set home H1 to 50–96 px, detail H1 to 43–76 px, H2 to 34–59 px, body 17 px with 1.58 line height. Lead text is 19–24 px. Keep reading paragraphs within 66 characters per line. Place engineering units beside numbers.

Home uses a two-column opening with the 4:3 photo on the right. Detail pages put the lead beside a project figure or fact panel, followed by a narrow contribution column and a wide reading column. Project materials and a next-entry link close the page. Role and leadership entries follow the same reading order with fewer sections. The résumé is a single printable column.

At 680 px and below, stack the identity above the four visible navigation links. Put the figure after the lead and before the contribution. Stack archive groups and the baseline rows in DOM order. At tablet widths keep columns fluid. Underline links on focus and hover. Give primary controls and mobile navigation a minimum 44 px target. Keep status meaning in text. No entry animations are needed.

### Interactions and edge cases

The name goes home. All work opens the full index. Category links jump to named sections and each entire row opens a detail route. The final link on a detail returns to its index section. A second link advances to the next entry in index order. Contact goes directly to the address on the About page. The email opens the visitor’s mail app.

The recording disclosure expands inline. Use native audio controls and the description supplied on the page. Pressing play is the only way playback starts. Closing the panel pauses it. An original-recording link remains available. The hero image shows the four-guard test drone, with its full geometry visible.

The primary text on every route renders without JavaScript. The optional print button invokes the browser print dialog. Style print output in black on white, hide navigation and avoid splitting résumé entries. Use semantic headings, visible focus rings, a skip link, descriptive alt text, table headers and full link labels. Add the final public origin to canonical URLs once hosting is chosen.

## Home

/

### Can you hear a motor fault?

Our partner at D.Vision Aerials held his drone to his ear before flying. Our Praxis II team turned that listening habit into a repeatable test for motor faults.

Play the motor recording · Read the case study · Project poster

Photo caption — The test drone · Praxis II / D.Vision Aerials

#### How we chose the test

We compared four possible directions by cost, feasibility and what we could verify. We chose to record each motor separately and compare its sound with a healthy reference.

#### What I built

I built the sound-dampening enclosure, helped coordinate prototype tests and revised the desktop interface. I also helped write the team’s verification procedures.

### Spacecraft rendezvous

I built a Python simulation to choose when a spacecraft should fire two burns. In one test the spacecraft finished just 19 cm apart, moving at almost 12 m/s relative to each other.

Baseline — Let both spacecraft coast for one hour and measure their final separation and relative speed.

Optimization — Test 1,000 weight combinations for burn cost, separation and speed. Select four to validate.

Validation — Try seven starting states. The best weights met both rendezvous criteria in two cases.

Read the study · Read the draft report · Explore the code

### On my workbench

#### A robotic hand that follows mine

At U of T Humanoid Robotics, I got a simulated hand to follow my own hand through a camera.

See the hand controller · Browse all work

## Work & experience

/work/

### Engineering & research

Drone motor diagnostics — Praxis II · acoustic testing for D.Vision Aerials

Spacecraft rendezvous — Independent Python simulation · two-burn optimization

A robotic hand that follows mine — U of T Humanoid Robotics · vision-based control

Whiteboard roller support — Praxis I · left-handed writing and prototype tests

Structural bridge design — CIV102 · structural analysis and load testing

### Hackathons & competitions

CognitiveSense — GenAI Genesis · smart-mirror streaming and display

TheGreatLockIn — NewHacks · React frontend and calendar debugging

Anonify — HuskyHack · event-photo redaction

Yaqeen — SPACE Hackathon · source-grounded Islamic rulings

I4 Case Competition — First place · lunar helium-3 process design

### Experience

Useful Automation — AI engineering intern · agent validation

U of T Formula Racing — Driverless deep perception · classifier evaluation

White Sand SRL — Quality assurance intern · DataDive release testing

Grid 3PL & Prep Services — Inventory manager · ten seller accounts

### Leadership

Frosh Week Build Battle — Co-chair · wooden record-player build

The Shattered Fellowship — SSICSIM co-director · 22-character crisis committee

Maple High School Model UN — Delegate affairs, technology and crisis direction

Intentions for Infinity — Volunteer project manager · food drives and events

### Coursework & earlier work

Programming projects — Five programs in algorithms and data structures

W11 rear-wing aerodynamics — High-school physics extended essay

### Education & awards

University of Toronto · BASc in Engineering Science · PEY Co-op · expected 2030

Maple High School · Secondary education

Outstanding Delegate · second place · CANMUN 2024 and UTMUN 2025

Grade 11 Functions Award · Maple High School

I4 Case Competition · first place · 2024 · team award

### Skills & tools

Programming — Python, C, C++, MATLAB and React

Analysis & perception — NumPy, SciPy, OpenCV, MediaPipe, PyTorch, TensorRT and NVIDIA DeepStream

Development — FastAPI, Docker and Git

Methods — Numerical optimization, signal analysis, computer vision, robotics, algorithms and data structures

## About & contact

/about/

### About Hasnain

I’m Hasnain Heryani, an Engineering Science student at the University of Toronto. I like the point in a project when I can finally put a prediction next to something I’ve measured.

### What I watch for at Le Mans

The Ferrari 499P has my attention through a whole lap. I’m interested in how much grip the car can carry into a corner, what that costs on the straight, and how the hybrid system changes the choices available to the engineers. The sound is part of the appeal, too.

### Away from the equations

I also like making things other people can take part in. That’s how a wooden record player for incoming engineering students and a 22-character Lord of the Rings committee ended up in the same portfolio.

### Get in touch

I’d be happy to talk about internships, undergraduate research or a project you’d like to build together.

[hasnainheryani@gmail.com](mailto:hasnainheryani@gmail.com)

[LinkedIn](https://www.linkedin.com/in/muhammad-hasnain-heryani/)

[GitHub](https://github.com/Hasi-7)

## Résumé

/resume/

Muhammad Hasnain Heryani · Engineering Science · University of Toronto. Display email, GitHub and LinkedIn, followed by print and browse actions. Use the exact education, award and skills lists above. For each role below, show its title, metadata and the “My contribution” paragraph from its detail entry. The bundled résumé shows the complete typeset copy.

Technical projects — drone, spacecraft, CognitiveSense and the simulated hand. Experience — Useful Automation, U of T Formula Racing, White Sand and Grid 3PL. Leadership — Build Battle, The Shattered Fellowship, Maple Model UN and Intentions for Infinity.

## Work detail pages

### Drone motor diagnostics

/work/drone-motor-diagnostics/

Praxis II · D.Vision Aerials

Our partner held his drone to his ear before flying. We built a bench test that compared the sound of each motor with a healthy reference.

#### My contribution

I built the sound-dampening enclosure, helped coordinate the prototype tests, revised the desktop interface and helped write our verification procedures.

#### Choosing what to test

The brief covered pre-flight checks. As a team, we compared four directions by cost, feasibility and what we could verify. Motor faults gave us a focused question and a habit we could observe. We then compared ways of measuring the motor, including sound, vibration and electrical signals.

#### One motor at a time

We recorded the motors separately. The app used frequency analysis, including Welch power spectral density, to compare a sample with a healthy recording. Keeping the other motors quiet gave the comparison a clearer starting point.

#### Checking the test itself

I investigated how flight-controller PID settings changed the output. We also repeated baseline recordings. The prototype returned a status in about three to four seconds of analysis. The result describes our prototype under test conditions.

[Listen to Motor 1](https://drive.google.com/file/d/11ZSVpaguH0i4qrpecCrfmTKe3UB97wVH/view)

[Read the project poster](https://drive.google.com/file/d/1nTEuo5PuWcyI0uEeWUgOcoHgKxfvqY5Z/view)

[View my app commits](https://github.com/Hasi-7/drone_motor_preflight_diagnostics_app_praxis/commits?author=Hasi-7)

[Explore the code](https://github.com/Hasi-7/drone_motor_preflight_diagnostics_app_praxis)

### Spacecraft rendezvous

/work/spacecraft-rendezvous/

Independent research · Python

A spacecraft in my simulator finished 19 centimetres from its target while moving past it at almost 12 metres per second. Closing the gap solved only half the problem.

#### My contribution

I wrote the simulator and optimizer, chose the baseline and validation tests, and investigated how solver tolerance changed the result.

#### Establish a baseline

I let both spacecraft coast for one hour. In the 1 km along-track case, the final separation was 2,568.4 m and relative speed was 2.011 m/s. That gave each two-burn plan the same reference.

#### Change the objective

I tested 1,000 combinations of weights for burn cost, separation and relative speed, then selected four for validation. A position-heavy solution got within 0.188 m, with 11.829 m/s of relative speed. The overall-winning weights gave 16.0 m and 0.037 m/s on that case.

#### Test what generalizes

I tried seven starting states. The best weights met both criteria in two cases. Re-running the same winning burn plan at tighter integration tolerances changed its 1 km result to 74.6 m and 0.039 m/s. That sensitivity belongs beside the headline result.

Table, 1 km along-track case. No burns: 2,568.4 m and 2.011 m/s. Position-heavy: 0.188 m and 11.829 m/s. Overall-winning weights: 16.0 m and 0.037 m/s. Same plan at tighter tolerances: 74.6 m and 0.039 m/s. Compare both measurements with the 1,000 m and 1 m/s criteria.

[Read the draft report](https://github.com/Hasi-7/Multiple_Impulse_Spacecraft_Rendezvous_Optimization/blob/main/report_outline.pdf)

[Explore the simulation](https://github.com/Hasi-7/Multiple_Impulse_Spacecraft_Rendezvous_Optimization)

### A robotic hand that follows mine

/work/simulated-robotic-hand/

U of T Humanoid Robotics · controls

I got a simulated robotic hand to follow my hand through a camera. Opening and closing my fingers gives me an immediate way to see what the controller thinks I did.

#### My contribution

I built the computer-vision hand controller and connected it to the simulated hand.

#### From gesture to motion

The camera captures my hand. The controller interprets its pose and passes a command to the simulated hand. I can compare the movement I intended with the movement on screen.

#### Where the work stands

The camera-to-simulation loop is working. The next question I want to test is which movements the mapping reproduces consistently. Physical-hand behaviour is still an open question.

### Whiteboard roller support

/work/whiteboard-roller/

Praxis I · human-centred design

A left-handed writer can drag a wrist through a line of fresh marker ink. Our team designed a wrist-mounted roller support for the Engineering Science common room.

#### My contribution

I contributed to user research, mechanism evaluation and prototype testing, with a focus on the writer’s hand position.

#### Watch the hand

The useful design constraint was the path of the wrist across the board. Preventing a smudge meant supporting a natural writing posture while keeping the hand clear of fresh ink.

#### Try the mechanism

We evaluated prototypes for how the support moved against the board and how it felt to use. The wrist-mounted roller became the design we documented in the team report.

In our comparisons, both the roller and dummy-marker concepts reduced smudging. The roller kept writing speed closer to the unsupported baseline, which helped us choose it.

[Read the team report](https://drive.google.com/file/d/1yrITgSFh9R5tClaHmVfi-6g5UJb5xi8v/view)

### Structural bridge design

/work/structural-bridge/

CIV102 · structural analysis

Our four-person team designed a model bridge within limits on materials, geometry and load. The physical bridge passed the required weight test.

#### My contribution

I worked with the team on the MATLAB analysis, design iterations and evaluation of possible failure modes.

#### Choose a section

Changing the cross-section changed how the limited material carried load. We compared design options in MATLAB and used the predicted failure modes to guide the next iteration.

#### Build and load

We built the selected geometry and put the finished bridge through the course load test. The pass gave us a physical check on the assumptions behind the design.

We put diaphragms closer together near the supports, where shear demand was higher. The final box-like section also used a double-layer top deck and an internal spine through the high-moment region.

[See the bridge in my earlier portfolio](https://github.com/Hasi-7/Personal_Portfolio/blob/main/StudentEngineerPortfolio.pdf)

### CognitiveSense

/work/cognitivesense/

GenAI Genesis · 2026

We built a smart-mirror prototype that responded to visible cues associated with fatigue and distraction. I led the Raspberry Pi implementation, from streaming camera input to the mirror display.

#### My contribution

I owned device streaming and hardware-facing display integration. I also helped plan how the shared backend would serve the desktop and mirror experiences.

#### Make the mirror part of the system

The mirror needed to capture an input, exchange data with the processing workflow and display feedback on the device. That made the Raspberry Pi integration central to the demo.

#### What the demo showed

Our team connected a MediaPipe-based vision workflow with the mirror and a backend using FastAPI and Docker. The result was a working hackathon demonstration of the feedback loop.

[See the hackathon submission](https://devpost.com/software/null-aznup4)

[Explore the repository](https://github.com/Hasi-7/CognitiveSense)

### TheGreatLockIn

/work/thegreatlockin/

NewHacks · 2025

We made a focus-planning app that places events into a weekly calendar. My part was making those events appear where the user expected them.

#### My contribution

I helped design the frontend in Figma, built React components and debugged event placement in the calendar view.

#### Make the week readable

The team connected planning and calendar features. The frontend needed to make a new event easy to locate in the context of the rest of the week.

#### Trace an event onto the screen

I worked through how calendar data reached the React view and corrected placement problems. The week view was our visible check that the flow had worked.

[See the NewHacks demo](https://devpost.com/software/thegreatlockin)

### Anonify

/work/anonify/

HuskyHack · privacy tooling

What happens when someone wants to attend an event without appearing in its photo gallery? Our team prototyped a way for attendees to opt out of identifiable event photos.

#### My contribution

I worked on Anonify as part of the hackathon team. The submission documents the shared prototype and its organizer and attendee flows.

#### An opt-out the organizer can act on

An attendee joins an event and supplies a reference photo when opting out. The organizer can apply that preference to event images through the dashboard.

#### Keep the edit across reloads

The prototype tied redacted images to stored event and preference data. Persistence mattered because a photo could return to the gallery on a later visit.

[See the team demo](https://devpost.com/software/anonify-gojryz)

[Explore the code](https://github.com/Hasi-7/anonify)

### Yaqeen

/work/yaqeen/

SPACE Hackathon · 2026

We built a tool for finding a scholar’s published Islamic rulings. The answer keeps its source attached, and the reader can compare where different scholars’ records address the same question.

#### My contribution

I led the backend, retrieval, dataset, testing and product framing. My teammates built the frontend.

#### Start with the source

I structured the ruling records with source and verification information. Retrieval filters by the selected scholar before matching the question to eligible records.

#### Design for a missing answer

When the available records do not support an answer, the backend can return “Not found.” I also implemented comparison across scholars and multilingual question handling.

[View the team pitch](https://docs.google.com/presentation/d/19ZnwJW6KQI-Mzmhk4Y6lsWYeH7LExFxax_QEt7VpcEY/edit)

[Explore the retrieval code](https://github.com/Hasi-7/Yaqeen)

### I4 Case Competition

/work/i4-case-competition/

Waterloo Industry 4.0 · 2024

Our team won first place with a proposed process for extracting helium-3 on the Moon. We compared design choices using helium yield per dollar.

#### My contribution

I worked with the team on the proposed process and on presenting it through a 3D model.

#### Choose a basis for comparison

Yield alone would favour any design that extracted more helium. Comparing yield per dollar brought the cost of the proposed operation into the same decision.

#### Make the proposal inspectable

We presented a 3D model so the judges could follow the proposed process. The case competition awarded our team first place.

### Useful Automation

/work/useful-automation/

AI engineering intern · 2026

I designed tests to help the team decide when a personal AI assistant could be trusted to act on a user’s behalf.

#### My contribution

I set up isolated tests, defined pass criteria and wrote a validation report that tied findings to observed behaviour.

#### Define success before running the test

For each scenario I documented the user’s intent, the expected action and the evidence needed for a pass. Mock data made it possible to compare repeated runs.

#### Report what was tested

I separated completed scenarios from unexercised cases. The report gave the team a way to review observed behaviour and decide which integration issues needed another test.

### U of T Formula Racing

/work/formula-racing/

Driverless deep perception · 2025–26

I trained and evaluated classifiers for the driverless perception team. The most useful examples were often the ones the model got wrong.

#### My contribution

I worked with labelled sensor data, documented failure modes and contributed to inference optimization with NVIDIA DeepStream and TensorRT.

#### Read the mistakes

I reviewed classifier behaviour on labelled examples and documented where predictions failed. That gave our hardware, controls and software teammates concrete cases to discuss.

#### Consider the inference pipeline

Training was one part of the work. I also contributed to the team’s investigation of how inference could run efficiently in the driverless stack.

[Explore the classifier repository](https://github.com/Hasi-7/classifier_UTFR)

### White Sand SRL

/work/white-sand/

Quality assurance intern · May 2024–March 2025

I tested DataDive, a market analysis and listing tool for Amazon sellers. A large part of my job was turning a user’s report into a defect a developer could reproduce.

#### My contribution

I validated more than 100 releases, supported over 50 deployments and documented roughly 100 reproducible bugs in Jira.

#### Work backwards from a report

I investigated around 200 user-reported issues. I worked with developers and external data providers to narrow down whether a problem came from application behaviour or the underlying data.

#### Make a retest possible

Clear reproduction steps and expected results made it possible to check a fix against the original issue during release testing.

### Grid 3PL & Prep Services

/work/grid-3pl/

Inventory manager · fulfillment operations

I tracked inventory and prepared shipments across ten Amazon seller accounts. Each spreadsheet entry had to correspond to goods we could locate, inspect and pack.

#### My contribution

I maintained the tracking sheets, checked incoming goods, labelled products and prepared protective packaging.

#### Receive and reconcile

I inspected goods and kept stock records organized by seller account. Keeping the record aligned with the physical items made the next shipment easier to prepare.

#### Prepare for the trip

The last part was physical. I labelled individual products and packed boxes to protect their contents in transit.

### Frosh Week Build Battle

/work/build-battle/

U of T Engineering Society · co-chair

We designed a wooden record-player build for incoming engineering students. A prototype was only the start. We also had to make the build teachable across three sessions.

#### My contribution

I co-led planning and delivery, prepared CAD models and drawings, tested bearings and helped turn the assembly into instructions volunteers could use.

#### Design for the people assembling it

Bearing tests and assembly drawings helped us settle the build. We translated that work into kits, instructions and supervised tool stations for students who might be picking up a tool for the first time.

#### Run it in three sessions

My co-chair and I coordinated rooms, volunteers, kits, schedules and tool allocation. The event was designed for up to 350 students per session. That figure describes planned capacity.

### The Shattered Fellowship

/work/shattered-fellowship/

SSICSIM · committee co-director

How do you give 22 characters different powers and still give everyone a reason to act? I co-designed a Lord of the Rings crisis committee around that question.

#### My contribution

I co-authored the 58-page background guide, helped balance the character roster and specified interactive-map requirements for a separate software team.

#### Balance the characters

We used a matrix to compare difficulty and influence across the 22 roles. It let us examine a character’s opportunities alongside everyone else’s, rather than treating each brief in isolation.

#### Translate rules into map behaviour

Movement, discovery, conflict and corruption all needed consequences delegates could understand. I specified what the map should track and what information each participant could see.

### Maple High School Model UN

/work/maple-model-un/

Delegate affairs & technology · crisis director

I worked on both sides of the conference, helping delegates register and running the fictional Wizarding World crisis committee.

#### My contribution

I managed 150+ registrations, answered 50+ inquiries, maintained the conference website and wrote committee materials.

#### Before delegates arrived

I handled registration questions, kept the website current and resolved technical issues. Those tasks shaped what participants knew before they entered the room.

#### Inside the committee

As crisis director, I developed background and character material that delegates could use to make decisions. I also competed as a delegate, earning Outstanding Delegate at CANMUN 2024 and UTMUN 2025.

### Intentions for Infinity

/work/intentions-for-infinity/

Volunteer project manager · 2023–25

I helped organize school-wide events, food drives and fundraisers. The work often came down to making the day run when fewer volunteers arrived than expected.

#### My contribution

I coordinated event logistics, adjusted staffing and helped lead a food drive that raised over $10,000 as a team.

#### Organize around volunteers

We planned activities for a school community of more than 1,000 students. I helped cover staffing gaps and kept the remaining tasks moving during events.

#### A team fundraising result

Our food drive raised over $10,000. My contribution was the planning and coordination behind the event.

### Programming projects

/work/programming-projects/

Engineering Science · algorithms coursework

Five small programs gave me five different ways to frame a problem, from looking up the start of a word to finding a path through an image.

#### My contribution

I implemented these coursework projects in C and Python.

#### Ranked autocomplete

I used binary search in C to find the range of entries matching a prefix, then ranked the matching suggestions.

#### Seam carving

I used dynamic programming in C to find a low-energy seam through an image so its dimensions could be reduced.

#### Gomoku AI

I wrote a game-playing program that evaluates board patterns to choose a move.

#### Gamified simulation

I encoded the rules and state changes of a points-based simulation, then checked how the state evolved across sequences of actions.

#### Semantic similarity

I compared words using the contexts in which they appeared. The program used those representations to select a likely synonym.

[Ranked autocomplete](https://github.com/Hasi-7/ESC190_Autocomplete_Project1)

[Gomoku AI](https://github.com/Hasi-7/GomokuESC180Project2)

[Gamified simulation](https://github.com/Hasi-7/gamify)

[Semantic similarity](https://github.com/Hasi-7/ESC180_Project_3_synonyms_semantic_similarity)

### W11 rear-wing aerodynamics

/work/w11-rear-wing/

High-school physics extended essay

I used a simplified model of the 2020 Mercedes W11 rear wing to explore how changing its angle could affect drag and estimated straight-line speed at Sakhir.

#### My contribution

I combined aerodynamic theory, geometric estimates and race data, then documented the assumptions that limited the comparison.

#### What I compared

I varied the rear-wing angle in the model and compared estimated drag and straight-line performance. The estimates depended on the geometry and operating assumptions I chose.

#### What stayed with me

This was an early exercise in asking how far a simplified model could take me. The trade-off between cornering grip and straight-line speed still interests me when I watch endurance racing.

## Missing page

/404.html

### Page not found.

This link doesn’t lead to a portfolio page.

Browse all work · Go to homepage

## Evidence and maintenance

The drone page separates the team’s scope decision from Hasnain’s enclosure, interface, coordination and verification work. Use the recording as a sample. The spacecraft report is a draft. The hand demo is simulated. Build Battle’s capacity is a planning number. Yaqeen’s UI belongs to the team. Describe Anonify at team level unless personal ownership is documented.

Keep the original photo, audio and two engineering figures in assets/. The SVG under handoff/ contains the approved opening layouts and embedded drone photo. The package includes a master-record coverage audit and project links. For work with limited public evidence, the detail page itself gives the account. Preserve that scope when publishing.
