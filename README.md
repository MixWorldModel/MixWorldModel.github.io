# MixWorld website concept

**MixWorld: Sim-and-Real Co-Training for Robotic World Models**

Build a single scrolling research page around one question. Can a robot imagine the consequences of four actions well enough to choose one? Start with a real example, explain how the model learns, then return to that example and show what happened.

## Opening screen

Small project name, paper title, authors and affiliations from main.tex, and verified resource links. Use the rest of the screen for a synchronized demonstration.

    Real observation       Four imagined futures        Real outcome
    ┌───────────────┐      ┌─────────┬─────────┐        ┌───────────────┐
    │               │      │    1    │    2    │        │               │
    │  Wrist view   │      ├─────────┼─────────┤        │ After action  │
    │               │      │    3    │    4    │        │               │
    └───────────────┘      └─────────┴─────────┘        └───────────────┘
                     Play / pause   ━━━●━━━━━━   Wrist / Exo

Use A03 first. Hold the initial observation, play four candidate clips together, mark the recorded selection with a teal outline and a check, then reveal the actual after-frame. The outcome is a still. Never interpolate an executed trajectory. Keep original candidate IDs. Offer A19 as a second example. Label recorded examples as precomputed.

## Scroll sequence

1. **Where do the cameras look from?** Two equally scaled robot scenes, DROID and MolmoBot-Data. Begin with both shoulder clusters visible. Rotate both together from perspective to overhead. A visitor can select a calibrated pyramid to open its matched observation and task. Distinguish nearest displayed poses from exact calibration. Show a relative density legend per dataset and identify representative sampling. Below, play missed grasp, collision and slip as three short ordered sequences.
2. **How does MixWorld learn?** Reuse the two dataset colors as trajectories enter a training batch. Animate observation history, robot states and an action sequence entering the model, then reveal the predicted frames. A training detail control shows the two variants. For asymmetric dropout, dim one complete real sample's action embedding after encoding with probability 0.5. Keep simulation embeddings visible. Illustrate DCL with paired changes across two time intervals. Keep training-only details out of inference playback.
3. **What changes in the predictions?** Switch between object interaction, randomized exo viewpoint and missed grasp. Align ground truth, Ctrl-World and MixWorld at the same instant. Show stills as stills until corresponding clips are available. Display the exact variant for each example once verified.
4. **Can we evaluate a policy?** Link the two nine-point scatterplots by highlighting the same policy–task pair. Use the identity line as a reference. Lead with Spearman correlation, 0.196 to 0.475. Explain the nine points and give Pearson and MMRV in the expanded view.
5. **Which action should the robot execute?** Return to the opening example. Let the visitor pick a candidate before revealing the recorded choice. Show the four-task chart with 95% credible intervals, 30 trials per task per method. Overall success was 33.3% for policy alone, 35.8% with Ctrl-World search and 52.5% with MixWorld search. Report +16.7 percentage points versus Ctrl-World search.
6. **Experimental results.** Organize by video quality, human preference, and WorldArena. Separate the main evaluation from the matched 70k-step ablation. Naïve Mix scores 63.41 and 63.56 respectively. Include the DROID-only control in the latter. Provide readable tables, scope and metric directions. End with limitations, citation and acknowledgments.

## Visual direction and implementation

Use warm white, charcoal type, a restrained serif headline and sans-serif labels. Blue identifies real data, green simulation, teal MixWorld and amber the world model module. Use a 1160 px content area, generous vertical spacing and minimal chrome. Keep video edges aligned. Avoid text over footage. On phones stack the initial and final stills around the candidate grid.

Start with HTML, SVG and synchronized local video. Use a shared scrubber and pause playback offscreen. Provide keyboard controls, reduced-motion stills, text descriptions and static fallbacks. Load heavy assets only near their section. Prefer pre-rendered camera transitions with projected hotspots for the first prototype. Add interactive 3D only if free rotation is useful. Confirm redistribution permissions before publishing episode footage.

## Local sources

- Paper archive in Downloads, MixWorld-arxiv.zip. Use sections 04 and 05 for method and evaluation details.
- data/bestofn_judge_examples for recorded candidates and before/after frames.
- data/droid_cameras_scene.npz and data/molmobot_cameras_scene.npz for pose geometry.
- outputs/stages/04_simulation_dynamics/deformable_camera_manifest.json for example matches.
- assets/simulation_dynamics and assets/teaesr_figure for qualitative frames.
- outputs/policy_evaluation, outputs/best_of_n_results/four_tasks and outputs/worldarena for plots.

First prototype milestone: one working A03 reveal and a linked two-dataset camera comparison on desktop and mobile.
