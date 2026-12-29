# XR design practices, barriers and proposed test programme

Navigation to current guidance and DRAFT barrier and acceptance-test indexes. The handbook owns full procedures and criteria. The BBC-derived barrier numbers are original research categories, not diagnoses; responses and test applicability are proposals. No entry documents executed testing, certification or a universal threshold. Confirm scope, variants, stop criteria and applicable conditions before evaluation.

Coverage: 15 registered barriers and 24 existing proposed tests. The source notes that the BBC describes 14 barriers but lists 15; this view preserves all 15. Agentic hypotheses and comparative evaluation remain separate from the numbered test programme.

## Contents

- [Design practices](#design-practices)
- [Identified barriers](#identified-barriers)
- [Proposed tests](#proposed-tests)
- [Agentic design and proposed evaluation](#agentic-design-and-proposed-evaluation)

## Design practices

| Handbook chapter | Intended use |
| --- | --- |
| [2 Design principles](../Inclusive_Design_Guidance_VR_XR_AR.md#2-design-principles) | Frame comparable value and agency; design the whole journey. |
| [3 Research and design methodology](../Inclusive_Design_Guidance_VR_XR_AR.md#3-research-and-design-methodology) | Map demands, recruit inclusively and distinguish exploration from validation. |
| [4 Catalogue of identified barriers](../Inclusive_Design_Guidance_VR_XR_AR.md#4-catalogue-of-identified-barriers) | Identify source-based barriers without treating proposed responses as proven. |
| [5 Physical products and ergonomics](../Inclusive_Design_Guidance_VR_XR_AR.md#5-physical-products-and-ergonomics) | Plan fit, posture, physical hardware and support. |
| [6 Input selection and manipulation](../Inclusive_Design_Guidance_VR_XR_AR.md#6-input-selection-and-manipulation) | Separate actions from movements and evaluate input alternatives. |
| [7 Movement orientation and comfort](../Inclusive_Design_Guidance_VR_XR_AR.md#7-movement-orientation-and-comfort) | Support orientation, motion choices and stopping. |
| [8 Visual and nonvisual access](../Inclusive_Design_Guidance_VR_XR_AR.md#8-visual-and-nonvisual-access) | Design for visual and nonvisual discovery, reading and interaction. |
| [9 Hearing speech and communication](../Inclusive_Design_Guidance_VR_XR_AR.md#9-hearing-speech-and-communication) | Provide usable communication and audio alternatives. |
| [10 Cognition learning and sensory experience](../Inclusive_Design_Guidance_VR_XR_AR.md#10-cognition-learning-and-sensory-experience) | Reduce unnecessary cognitive, memory and sensory demands. |
| [11 Additional requirements for AR and mixed reality](../Inclusive_Design_Guidance_VR_XR_AR.md#11-additional-requirements-for-ar-and-mixed-reality) | Address environmental variation, tracking, anchors and attention in AR. |
| [12 Design redundancies and competing needs](../Inclusive_Design_Guidance_VR_XR_AR.md#12-design-redundancies-and-competing-needs) | Evaluate redundant meaning and competing access choices. |
| [13 Software architecture and service design](../Inclusive_Design_Guidance_VR_XR_AR.md#13-software-architecture-and-service-design) | Preserve accessible state, personalisation, privacy and companion access. |
| [14 Performance reliability and measurement](../Inclusive_Design_Guidance_VR_XR_AR.md#14-performance-reliability-and-measurement) | Agree measurable reliability and performance in the actual pipeline. |

## Identified barriers

Source: [barrier catalogue](../barriers.yaml) and [handbook chapter 4](../Inclusive_Design_Guidance_VR_XR_AR.md#4-catalogue-of-identified-barriers). Test routes below are those recorded on each barrier record; this is not an exhaustive coverage mapping.

| Barrier ID | Demand | Proposed design responses | Recorded tests |
| --- | --- | --- | --- |
| 1.1 — Controller holding | Sustaining a grip, location or orientation; recovering a dropped device | Supported or mounted input; Rest positions; Alternative controls; Recoverable objects | [T03](../Inclusive_Design_Guidance_VR_XR_AR.md#t03-fit-posture-and-sustained-comfort), [T04](../Inclusive_Design_Guidance_VR_XR_AR.md#t04-physical-handling-and-recovery), [T05](../Inclusive_Design_Guidance_VR_XR_AR.md#t05-complete-alternative-input-routes) |
| 1.2 — Controller orientation | Repeated accurate aiming or rotation, including while targets move | Adjustable tolerance; Selection lists; Axis constraints; Independent confirmation | [T05](../Inclusive_Design_Guidance_VR_XR_AR.md#t05-complete-alternative-input-routes), [T06](../Inclusive_Design_Guidance_VR_XR_AR.md#t06-targeting-precision-and-confirmation) |
| 1.3 — Input press and hold | Maintaining pressure, especially while moving | Toggle, latch or sequential activation with clear state and cancellation | [T05](../Inclusive_Design_Guidance_VR_XR_AR.md#t05-complete-alternative-input-routes), [T07](../Inclusive_Design_Guidance_VR_XR_AR.md#t07-holding-timing-and-simultaneous-actions) |
| 1.4 — Multiple input | Simultaneous buttons, multiple controllers or coordinated movements | Single-device routes; Sequential actions; Assisted manipulation | [T05](../Inclusive_Design_Guidance_VR_XR_AR.md#t05-complete-alternative-input-routes), [T07](../Inclusive_Design_Guidance_VR_XR_AR.md#t07-holding-timing-and-simultaneous-actions) |
| 1.5 — Reach and balance | Reaching overhead or to the floor, leaning or maintaining balance | Bring objects to the person; Seated routes; Adjustable workspace; Retrieval | [T03](../Inclusive_Design_Guidance_VR_XR_AR.md#t03-fit-posture-and-sustained-comfort), [T08](../Inclusive_Design_Guidance_VR_XR_AR.md#t08-reach-height-and-balance) |
| 2.1 — Comprehension | Inferring what is possible, interactive or next | Consistent affordances; Safe practice area; On-demand action explanations | [T01](../Inclusive_Design_Guidance_VR_XR_AR.md#t01-entry-setup-and-onboarding), [T13](../Inclusive_Design_Guidance_VR_XR_AR.md#t13-understanding-memory-and-interruption) |
| 2.2 — Expectation | Unexpected feedback, body representation or a threatening situation | Preview transitions; Predictable responses; Meaningful control over exposure | [T02](../Inclusive_Design_Guidance_VR_XR_AR.md#t02-stop-exit-and-physical-recovery), [T13](../Inclusive_Design_Guidance_VR_XR_AR.md#t13-understanding-memory-and-interruption), [T14](../Inclusive_Design_Guidance_VR_XR_AR.md#t14-sensory-settings-and-transitions) |
| 2.3 — Way finding | Discovering a route or achieving precise positioning | Named destinations; Landmarks; Guidance; Forgiving arrival zones | [T09](../Inclusive_Design_Guidance_VR_XR_AR.md#t09-way-finding-and-return), [T10](../Inclusive_Design_Guidance_VR_XR_AR.md#t10-nonvisual-world-interaction) |
| 2.4 — Timing | Acting before an interaction, narrative or decision expires | Adjustable pacing; Pause; Replay; Equivalent untimed routes | [T07](../Inclusive_Design_Guidance_VR_XR_AR.md#t07-holding-timing-and-simultaneous-actions), [T13](../Inclusive_Design_Guidance_VR_XR_AR.md#t13-understanding-memory-and-interruption) |
| 2.5 — Focus and memory | Remembering controls and goals, maintaining focus or recovering after distraction | Persistent objectives; Consistent mappings; Resumable tasks; Selective prompts | [T13](../Inclusive_Design_Guidance_VR_XR_AR.md#t13-understanding-memory-and-interruption), [T18](../Inclusive_Design_Guidance_VR_XR_AR.md#t18-settings-persistence-and-combined-configurations) |
| 2.6 — Sensory | Intolerable physical contact, sound, brightness, texture or movement | Fit options; Adjustable sensory content; Easy reduction of stimulation | [T03](../Inclusive_Design_Guidance_VR_XR_AR.md#t03-fit-posture-and-sustained-comfort), [T14](../Inclusive_Design_Guidance_VR_XR_AR.md#t14-sensory-settings-and-transitions), [T15](../Inclusive_Design_Guidance_VR_XR_AR.md#t15-locomotion-and-motion-comfort) |
| 3.1 — Colour contrast | Separating hands, objects or scene features from changing backgrounds | Configurable contrast; Outlines or backplates, tested across the scene | [T11](../Inclusive_Design_Guidance_VR_XR_AR.md#t11-text-contrast-and-visual-discovery) |
| 3.2 — Determining direction | Identifying orientation, including in symmetric environments or after movement | Distinctive landmarks; Orientation queries; Stable arrival conventions | [T09](../Inclusive_Design_Guidance_VR_XR_AR.md#t09-way-finding-and-return), [T10](../Inclusive_Design_Guidance_VR_XR_AR.md#t10-nonvisual-world-interaction) |
| 3.3 — Signage | Discovering and reading signs from the available position and direction | Multi-directional signs; Accessible copies; Alternatives to visual routing | [T09](../Inclusive_Design_Guidance_VR_XR_AR.md#t09-way-finding-and-return), [T11](../Inclusive_Design_Guidance_VR_XR_AR.md#t11-text-contrast-and-visual-discovery) |
| 3.4 — Text | Reading small, moving or short-lived information | Resizable stationary presentation; Persistence; Replay; Read-aloud | [T11](../Inclusive_Design_Guidance_VR_XR_AR.md#t11-text-contrast-and-visual-discovery), [T12](../Inclusive_Design_Guidance_VR_XR_AR.md#t12-captions-audio-alternatives-and-signing) |

## Proposed tests

Source: [draft test index](../tests.yaml). Applicability is proposed by the reviewer and must be confirmed, not an adopted scope. The summary points to each complete procedure and acceptance criteria. Do not treat a missing barrier mapping as a pass.

| Test and source procedure | Outcome to investigate | Proposed scope | Barrier IDs as recorded in test index |
| --- | --- | --- | --- |
| [T01 — Entry, setup and onboarding](../Inclusive_Design_Guidance_VR_XR_AR.md#t01-entry-setup-and-onboarding) | Discover requirements and complete setup through the agreed access route. | all_xr, venue_service | 2.1 |
| [T02 — Stop, exit and physical recovery](../Inclusive_Design_Guidance_VR_XR_AR.md#t02-stop-exit-and-physical-recovery) | Initiate stop, cease stimulation and recover physically without an inaccessible confirmation. Unresolved stop failure is release-blocking under the handbook. | all_xr | 2.2 |
| [T03 — Fit, posture and sustained comfort](../Inclusive_Design_Guidance_VR_XR_AR.md#t03-fit-posture-and-sustained-comfort) | Complete tasks in a supported posture, with workable fit and optical clarity. | vr_hmd, headset_ar_mr, handheld_ar | 1.1, 1.5, 2.6 |
| [T04 — Physical handling and recovery](../Inclusive_Design_Guidance_VR_XR_AR.md#t04-physical-handling-and-recovery) | Handle devices and recover safely with declared assistance where needed. | all_xr, venue_service | 1.1 |
| [T05 — Complete alternative input routes](../Inclusive_Design_Guidance_VR_XR_AR.md#t05-complete-alternative-input-routes) | Reach all essential actions and feedback through the alternative input route. | all_xr | 1.1, 1.2, 1.3, 1.4 |
| [T06 — Targeting precision and confirmation](../Inclusive_Design_Guidance_VR_XR_AR.md#t06-targeting-precision-and-confirmation) | Make reliable intentional selections and confirm or correct consequential actions. | all_xr | 1.2 |
| [T07 — Holding, timing and simultaneous actions](../Inclusive_Design_Guidance_VR_XR_AR.md#t07-holding-timing-and-simultaneous-actions) | Replace sustained or concurrent demands while preserving state, cancellation and meaningful timing. | all_xr | 1.3, 1.4, 2.4 |
| [T08 — Reach, height and balance](../Inclusive_Design_Guidance_VR_XR_AR.md#t08-reach-height-and-balance) | Bring essential content into a comfortable interaction zone without unsafe reach. | vr_hmd, headset_ar_mr, handheld_ar | 1.5 |
| [T09 — Way finding and return](../Inclusive_Design_Guidance_VR_XR_AR.md#t09-way-finding-and-return) | Understand destination and orientation and correct wrong turns. | vr_hmd, headset_ar_mr, handheld_ar | 2.3, 3.2, 3.3 |
| [T10 — Nonvisual world interaction](../Inclusive_Design_Guidance_VR_XR_AR.md#t10-nonvisual-world-interaction) | Understand and complete the essential task nonvisually under the declared support model. | all_xr | 2.3, 3.2 |
| [T11 — Text, contrast and visual discovery](../Inclusive_Design_Guidance_VR_XR_AR.md#t11-text-contrast-and-visual-discovery) | Discover and read essential content across supported settings and enlargement. | all_xr | 3.1, 3.3, 3.4 |
| [T12 — Captions, audio alternatives and signing](../Inclusive_Design_Guidance_VR_XR_AR.md#t12-captions-audio-alternatives-and-signing) | Understand essential audio or signed meaning without obscuring required actions. | all_xr, video_360 | 3.4 |
| [T13 — Understanding, memory and interruption](../Inclusive_Design_Guidance_VR_XR_AR.md#t13-understanding-memory-and-interruption) | Identify the next action and recover context without undisclosed coaching. | all_xr | 2.1, 2.2, 2.4, 2.5 |
| [T14 — Sensory settings and transitions](../Inclusive_Design_Guidance_VR_XR_AR.md#t14-sensory-settings-and-transitions) | Reduce optional stimulation without losing meaning and retain accessible stop. Expert-review hazardous stimuli before any participant exposure. | all_xr | 2.2, 2.6 |
| [T15 — Locomotion and motion comfort](../Inclusive_Design_Guidance_VR_XR_AR.md#t15-locomotion-and-motion-comfort) | Use an appropriate lower-motion route and record individual comfort outcomes. | vr_hmd, video_360 | 2.6 |
| [T16 — AR visibility and environmental variation](../Inclusive_Design_Guidance_VR_XR_AR.md#t16-ar-visibility-and-environmental-variation) | Keep essential AR information usable within the stated environmental envelope. | handheld_ar, headset_ar_mr | No explicit barrier ID recorded |
| [T17 — Tracking loss, anchors and permission failure](../Inclusive_Design_Guidance_VR_XR_AR.md#t17-tracking-loss-anchors-and-permission-failure) | Communicate tracking or permission failure, preserve work and revalidate consequential placement. | handheld_ar, headset_ar_mr | No explicit barrier ID recorded |
| [T18 — Settings persistence and combined configurations](../Inclusive_Design_Guidance_VR_XR_AR.md#t18-settings-persistence-and-combined-configurations) | Keep settings compatible and persistent as intended, with usable recovery and private reset. | all_xr | 2.5 |
| [T19 — Performance, endurance and load](../Inclusive_Design_Guidance_VR_XR_AR.md#t19-performance-endurance-and-load) | Sustain agreed device-specific performance and accessible degradation and recovery. | all_xr | No explicit barrier ID recorded |
| [T20 — Social participation and protection](../Inclusive_Design_Guidance_VR_XR_AR.md#t20-social-participation-and-protection) | Contribute to shared activity and operate protection controls without access-method penalty. | shared_xr | No explicit barrier ID recorded |
| [T21 — Channel loss and redundancy](../Inclusive_Design_Guidance_VR_XR_AR.md#t21-channel-loss-and-redundancy) | Retain enough meaning and control through channel loss to complete or safely stop. | all_xr | No explicit barrier ID recorded |
| [T22 — Privacy, assistance and companion control](../Inclusive_Design_Guidance_VR_XR_AR.md#t22-privacy-assistance-and-companion-control) | Choose and withdraw assistance, distinguish helper actions and retain private recovery. | all_xr, shared_xr | No explicit barrier ID recorded |
| [T23 — Service delivery and support](../Inclusive_Design_Guidance_VR_XR_AR.md#t23-service-delivery-and-support) | Obtain advertised support consistently without unsafe workarounds. | venue_service | No explicit barrier ID recorded |
| [T24 — Comparable outcomes across modes](../Inclusive_Design_Guidance_VR_XR_AR.md#t24-comparable-outcomes-across-modes) | Preserve essential outcome and agency across modes, or clearly record and address differences. | all_xr | No explicit barrier ID recorded |

Use the full [test programme and acceptance criteria](../Inclusive_Design_Guidance_VR_XR_AR.md#15-test-programme-and-acceptance-criteria) and [safe sessions and release guidance](../Inclusive_Design_Guidance_VR_XR_AR.md#16-safe-sessions-release-and-ongoing-improvement). Record actual build, device, input/output, preferences, conditions, assistance, observations, result and owner. Bench and expert review precede hazardous-stimulus exposure; never deliberately provoke a hazardous failure in a participant session.

## Agentic design and proposed evaluation

- [Six agentic hypotheses](../Designing_accessible_agentic_XR.md#4-six-hypotheses-about-what-could-improve): independent exploration, selective AR help, alternative action control, shared attention, adjustable exposure and participation beyond the headset. These are hypotheses, not tests or research findings.
- [LGIR+S criterion crosswalk](../Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md#criterion-by-criterion-crosswalk): design opportunities and proposed comparative evidence; use alongside the existing XR tests rather than assigning new test IDs.
- [Worked pilot proposal](../Designing_accessible_agentic_XR.md#5-worked-pilot-reviewing-a-virtual-library-entrance): illustrative planning, not observed outcomes.

## Maintenance

Run python navigation/build_human_catalogue.py with --check to detect drift. The view is outside the curated dataset export. Review changed source pins and editorial descriptions before regenerating.
