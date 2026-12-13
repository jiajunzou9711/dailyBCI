## Slide 1
On-slide text: Contextual gating of whisker-evoked responses / by frontal cortex supports flexible decision making | Parviz Ghaderi, Sylvain Crochet & Carl C. H. Petersen | Nature Communications 17:5982 (2026) · EPFL | Journal club
Notes:
Mouse study, head-fixed. Acute Neuropixels recordings in 5 cortical areas plus VGAT-ChR2 optogenetic inactivation. Laboratory of Sensory Processing, EPFL (Petersen lab).

## Slide 2
On-slide text: Same touch, different actions | Where is a tone-defined context held for 1 s? | Where does it meet the touch, and how does that become a lick? | Frontal wM2 and ALM hold the context as a stable state; / wM2 activity combines context and touch within ~30 ms.
Notes:
CLICK 1: the question - the identical whisker deflection leads to licking or not, depending on a tone heard 1 s earlier. So something must hold the context across the delay.
CLICK 2: second half - once the touch arrives, where is it combined with the context?
CLICK 3: the answer in one line, which the rest of the talk unpacks in four questions: which areas are necessary (Fig 2), how the context is held (Figs 3-6), where context and touch meet (Fig 7), how that becomes a lick (Fig 8).
Keep the claim modest: integration in wM2 is shown by timing and decoding, not by a causal test.

## Slide 3
On-slide text: Task | Lick only if a Go tone preceded the touch | Same C2 deflection; the tone 1 s earlier sets the rule.
Notes:
CLICK 1: five randomly interleaved trial types, 20% each. 100 ms tone (4 or 8 kHz, Go/Nogo assignment counterbalanced across mice), 1 s delay, then a brief C2 whisker deflection.
CLICK 2: the two rows to compare - Go-tone Whisker is rewarded, Nogo-tone Whisker is not. The whisker stimulus is identical.
CLICK 3: key line. The rule is set by the tone; the mouse has to carry it over the delay. (p.2, Fig 1b)

## Slide 4
On-slide text: Task | Mice use the tone: 78% vs 13% licks to the same touch | Licking needs both the Go tone and the touch.
Notes:
CLICK 1: lick probability for the five trial types, n = 35 sessions, 14 mice.
CLICK 2: Go-tone Whisker 78 +/- 2%, Nogo-tone Whisker 13%. Same touch, different response.
The other three types (Go-tone no whisker ~10%, No-tone whisker ~15%, Nogo no whisker ~1%) show the mice need both the Go tone and the touch. (p.3, Fig 1c)
CLICK 3: key line.

## Slide 5
On-slide text: Task | Recordings across five areas, with movements tracked on video | Quiet trials only; movements start ~30 ms after the touch.
Notes:
CLICK 1: acute Neuropixels probes in A1, wS1, wS2, wM2 and ALM; 10,294 neurons, 14 mice. Up to five areas simultaneously; 12 sessions covered all five (p.5, p.15).
CLICK 2: whisker, jaw and tongue tracked on video. Mice also move after the tone.
CLICK 3: so delay analyses use 'quiet' trials: no whisker or jaw movement in the last 200 ms of the delay (gray bar). Right panel: after the touch, whisker movement starts around 30 ms, jaw and tongue later (p.3, Fig 1d-f). Remember this 30 ms - it bounds the later analyses.
CLICK 4: key line.

## Slide 6
On-slide text: Q1 · Which areas are necessary? | Silence one area during one task epoch | 6 areas × 3 epochs; readout: licking on Go-tone Whisker trials.
Notes:
CLICK 1: VGAT-ChR2 mice; blue light activates inhibitory neurons and silences the local cortex. Six areas (A1, wS1, wS2, wM2, ALM, fpS1 as control) x three windows: auditory (-0.05-0.3 s), delay (0.4-0.85 s), whisker (0.95-1.2 s). Light ramps down ~100 ms before the next epoch. Inactivation only after mice were expert; masking light on all trials (p.3-4, Fig 2a).
CLICK 2: key line - readout is the lick probability on Go-tone Whisker trials.

## Slide 7
On-slide text: Q1 · Which areas are necessary? | Frontal activity is necessary for the context-dependent lick | Delay activity in wM2 and ALM is required; wM2 already during the tone.
Notes:
Columns revealed in task order.
CLICK 1: auditory epoch. wM2 -33% vs ALM -8%; the wM2-ALM difference is significant (FDR-corrected p = 0.009). A1 -39% is expected: the tone must be heard. (p.3)
CLICK 2: delay epoch. wM2 -45 +/- 7%, ALM -32 +/- 5%, wS1 -16%; A1, wS2, fpS1 not significant. Light is off before the touch, so this is about holding the context, not executing the lick.
CLICK 3: whisker epoch. Large effects in wM2, ALM, wS1, wS2 - but here decision and motor execution cannot be separated (no video in opto sessions).
CLICK 4: key line, back to the delay result: this motivates looking at delay activity in wM2/ALM.

## Slide 8
On-slide text: Q2 · How is the context held over the delay? | After a Go tone, wM2 and ALM fire more throughout the delay | Opposing changes partly cancel in the population average.
Notes:
Go minus Nogo firing, correct trials (Hit vs Nogo CR), quiet trials.
CLICK 1: population average. Black (wM2) and red (ALM) stay above zero through the delay and ramp up; sensory areas near zero. But the average is only ~1 Hz.
CLICK 2: per neuron, last 200 ms of the delay. In wM2, 20% increase (~8 Hz) and ~15% decrease (~3 Hz; text says 14%, pie 15%). Opposing changes partly cancel in the average.
CLICK 3: key line. (p.6-8, Fig 5a)

## Slide 9
On-slide text: Q2 · How is the context held over the delay? | Single trials: wM2 64%, ALM 61%, sensory areas 52% | The context is readable trial by trial in wM2 and ALM.
Notes:
Linear SVM, 50 simultaneously recorded neurons per area, Go vs Nogo correct trials, chance 50%.
CLICK 1: time course. A1 is highest in the first ~100 ms after the tone (it hears it), then falls; wM2 and ALM rise through the delay.
CLICK 2: last 200 ms of the delay: wM2 64 +/- 1%, ALM 61 +/- 1%, A1/wS1/wS2 52%. (p.8-9, Fig 5b)
CLICK 3: key line.

## Slide 10
On-slide text: Q2 · How is the context held over the delay? | Context remains decodable in the movement-null subspace | Movement trials included: wM2 74%, ALM 71%.
Notes:
Control for movement. Now trials WITH movements are included; neural activity is projected onto the subspace orthogonal to movement-related activity ('movement null space'; movement defined from video, p.9, p.17-18).
CLICK 1: time course in the null space.
CLICK 2: last 200 ms of the delay: wM2 74 +/- 2%, ALM 71 +/- 3%; A1 not significant. (p.9, Fig 5d)
Caveat: this removes movement dimensions that were measured; it cannot exclude unmeasured ones.
CLICK 3: key line.

## Slide 11
On-slide text: Q2 · How is the context held over the delay? | Go trajectories stabilize within ~200 ms | Hit and No-whisker CR converge; Nogo CR and Miss do not.
Notes:
PCA per area on trial-averaged activity, tone to touch (0-1 s, dots dark to light = time).
CLICK 1: sensory areas: trajectories return near the start for all trial types.
CLICK 2: wM2 and ALM: after the Go tone, Hit and No-whisker CR trajectories move away within ~200 ms and stay at an apparent fixed point until the touch; Nogo CR and Miss stay near the start.
Caveats: only the first 2 PCs; the code and Methods fit PCs on all four trial types (the legend says Hit and Nogo CR), so Miss is not a held-out test (p.9-10, p.18, Fig 6a).
CLICK 3: key line.

## Slide 12
On-slide text: Q2 · How is the context held over the delay? | Miss trials lack the sustained Go-state correlation | The state follows the Go tone, and is weak when the mouse fails to lick.
Notes:
Temporal correlation of the population state between 10 ms bins, relative to baseline. A red block = the state at one time resembles the state at another: a persistent state.
CLICK 1: Hit trials. In wM2 and ALM a red block from the tone to the touch.
CLICK 2: Nogo CR - no block.
CLICK 3: Go tone, no whisker, no lick - the block is there: it needs the Go tone, not the touch or the lick.
CLICK 4: Miss trials (Go tone, touch, no lick) - the block is weak. Correlational: entering the state goes with using the context. (p.9-11, Fig 6c)
CLICK 5: key line.

## Slide 13
On-slide text: Q3 · Where do context and touch meet? | Context only briefly modulates early sensory responses | A transient dip in wS1/wS2 at ~15 ms; later changes follow movement.
Notes:
Now the touch. Baseline-subtracted (50 ms before touch), 5 ms bins, Hit vs Nogo CR.
CLICK 1: single-neuron average, Go minus Nogo, with p-values on top. wS1 and wS2 show a transient reduction around 15 ms on Go trials; after ~30 ms most areas increase, likely with orofacial movements that begin then (p.11, Fig 7b).
CLICK 2: key line - next we ask whether the sensory representation itself differs.

## Slide 14
On-slide text: Q3 · Where do context and touch meet? | Along the whisker axis, Go and Nogo responses overlap | No significant context difference along the whisker axis.
Notes:
CLICK 1: projection on the whisker coding direction, defined from No-tone whisker trials without licking (first 30 ms). Blue Go and red Nogo overlap in all five areas; no significant difference (p.11-13, Fig 7c).
Caveat: CD Whisker was orthogonalized to CD Context (Gram-Schmidt, Methods p.18), so this axis excludes the context dimension by construction; 'no difference' = not detected here, no equivalence test.
CLICK 2: key line.

## Slide 15
On-slide text: Q3 · Where do context and touch meet? | Context becomes decodable in wM2 at 20 ms, in ALM at 25 ms | But correct trials confound context with the upcoming lick.
Notes:
SVM decoding of Go vs Nogo in 5 ms bins after the touch, baseline-subtracted.
CLICK 1: heat map of p-values (yellow = significant) and accuracy.
CLICK 2: A1 and wS2 have one significant bin at 15 ms only.
CLICK 3: persistent significance from 20 ms in wM2 and 25 ms in ALM, before movements begin (~30 ms). The 5 ms wM2-ALM difference was not tested statistically. (p.11, Fig 7d)
CLICK 4: key line - the transition: Hit vs CR also differ in the upcoming lick, so context and action are confounded here. Error trials are needed.

## Slide 16
On-slide text: Q4 · How does it become a lick? | At 30 ms, wM2 trajectories split by the upcoming lick | Only wM2 separates lick from no-lick, mainly along the context axis.
Notes:
First 30 ms after the touch, projected on two axes defined earlier: context (CD Context, Fig 6b) and whisker (CD Whisker). Dark = lick trials (Hit, False Alarm), light = no-lick (CR, Miss); colors = Go / Nogo / No tone.
CLICK 1: A1, wS1, wS2: lick and no-lick overlap. ALM: Hit separates, other lick trials not yet.
CLICK 2: wM2: two clusters by lick outcome, mainly along the context axis (p.11, Fig 8a).
CLICK 3: key line.

## Slide 17
On-slide text: Q4 · How does it become a lick? | At 30 ms, only wM2 also separates false alarms | Lick axis from spontaneous licks: wM2 tracks the upcoming action.
Notes:
Independent axis: CD Lick defined from spontaneous licks outside the task (Methods p.18).
CLICK 1: time course along CD Lick.
CLICK 2: at 30 ms. wM2: all lick trials (Go = Hit, Nogo = False Alarm, No tone) above no-lick trials. False alarms matter because the Nogo context predicts no lick, so the separation follows the upcoming action, not the context.
CLICK 3: ALM: only Hit trials are higher; false alarms not different at 30 ms. Later (0.2-0.4 s) ALM shows the largest lick effect (Suppl Fig 18) - that is an effect-size window, not an onset. (p.11, Fig 8b)
CLICK 4: key line.

## Slide 18
On-slide text: Model: wM2 combines context and touch to guide licking | Authors' model; the wM2 → ALM step is not tested causally.
Notes:
CLICK 1: authors' model (Fig 8c). Context (green) is held in wM2/ALM; the touch (orange) passes through wS1 -> wS2 largely unchanged; wM2 combines both and recruits ALM, which drives licking. Dashed arrows with '?' = proposed top-down effects, not tested.
CLICK 2: key line - what is shown vs proposed. Shown: necessity (inactivation), delay state, timing and decoding. Not shown: a causal test of the wM2 -> ALM step.

## Slide 19
On-slide text: Limitations | 1.  Context vs reward expectation: the Go tone predicts both. | 2.  Integration in wM2 is correlational; wM2 → ALM not tested causally. | 3.  Stable state shown descriptively; no perturbation test. | 4.  The 20–30 ms window is close to movement onset (~30 ms).
Notes:
One per click.
1 The Go tone also predicts reward, so 'context' and reward expectation are confounded (authors acknowledge, peer review).
2 Integration and lick prediction (Figs 7-8) are correlational.
3 The attractor-like state is shown in 2 PCs and correlations; no perturbation-recovery test.
4 The 20-30 ms window touches whisker-movement onset (~30 ms).

## Slide 20
On-slide text: Take-home | 1.  Frontal wM2 and ALM hold the context as a stable delay state. | 2.  Sensory cortex carries the touch largely unchanged by context. | 3.  wM2 activity combines context and touch within ~30 ms and predicts the lick. | Discussion / · How to separate context from reward expectation? / · Would silencing wM2 at 20–30 ms after touch remove the context effect?
Notes:
Three points, then two questions for discussion.
Q1: how would you separate context from reward expectation - e.g. a rule switch where the same tone predicts reward in one block and not the other?
Q2: would silencing wM2 only in the 20-30 ms window after the touch abolish context-dependent licking?

## Slide 21
On-slide text: Backup | Backup: wM2 delay activity is concentrated in deep layers
Notes:
Fig 3d: firing vs cortical depth, Go-tone Whisker trials. wM2 delay activity in infragranular layers, not superficial (p.6). Output-layer interpretation is ours; projection targets not tested.

## Slide 22
On-slide text: Backup | Backup: Go-selective delay clusters come from wM2 and ALM
Notes:
Fig 4: 29 clusters from each neuron's response profile. Clusters #11 and #25 (mainly wM2, ALM) fire during the delay of Go trials only; removing #11 lowers decoding by 3.8% (wM2) and 4.5% (ALM) (p.7-9, Fig 5c).

