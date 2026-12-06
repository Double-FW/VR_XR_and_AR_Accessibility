# Applying LGIR+S to XR: Design opportunities and evidence

**Double FW Ltd · Discussion paper · Version 0.1 · 6 December 2026**

An XR assistant offers to “bring that closer”. It might move a diagram in the person's private view, move a shared object for everyone, or move the person's virtual viewpoint. Those are different actions. They have different effects on the person's orientation, on other participants and on who should decide. The design starts with making that difference clear and giving the person a way to act on it.

This paper maps all 20 candidate LGIR+S criteria to design opportunities in virtual, augmented and mixed reality. It supports design, engineering, operations and evaluation teams working on a specific feature. Start with the task and barrier, find the relevant criteria, then design and test the whole journey through a plausible failure. The mappings and examples are proposed, with no product evaluation results. The [LGIR+S specification][spec] owns the criterion wording and applicability. The [Double FW XR handbook][handbook] owns the XR guidance and test catalogue. Each example below illustrates part of a criterion. A single example or handbook check cannot establish a criterion result on its own.

## Start from an XR design problem

| Design problem | Start with these LGIR+S criteria | XR handbook checks to adapt |
| --- | --- | --- |
| Getting into the experience, setting preferences and returning later | 1.6, 1.7, 4.9, 5.7–5.9 | T01 entry, T03 fit and comfort, T13 interruption, T18 settings |
| Exploring a scene or understanding an AR cue | 1.8, 1.9, 3.7, 4.6, 4.8, 5.6 | T09–T11 wayfinding and discovery, T16 AR visibility, T17 tracking |
| Moving, acting or changing sensory exposure | 2.6–2.8, 3.6, 4.8, 5.8 | T02 stop and exit, T05–T08 input and manipulation, T14–T15 sensory settings and movement |
| Communicating and shaping a shared decision | 1.6, 2.6–2.7, 3.8–3.9, 4.7, 5.8–5.9 | T12 communication, T20 social participation, T22 privacy and companion control |
| Continuing through another modality, a companion device or human support | 2.8–2.9, 4.8–4.9, 5.6–5.9 | T21 channel loss, T22 companion control, T23 service support, T24 comparable outcomes |

The index gives entry points. It does not settle applicability. Consider who uses or is affected by the agent, including collaborators, people nearby and people who join without a headset. Set the task, activity boundary and intended human outcome before choosing controls. Separate describing a scene, proposing a change, applying a personal setting and making a commitment that affects someone else. Test each according to its actual effects.

## Criterion-by-criterion crosswalk

### Legible

| Criterion | Design opportunity in XR | Proposed evidence |
| --- | --- | --- |
| **LGIRS-1.6 · Involvement and responsibility** | Identify agent participation in a shared prototype. Distinguish agent-generated annotations, proposals and confirmed edits. Make the responsible service and named human owner discoverable in and outside the room. | A participant can tell who suggested a change and who owns the outcome after joining midway or switching to a companion screen. |
| **LGIRS-1.7 · Scope and memory** | Explain what the agent can sense and change, for how long, and whether it can recall layout, anchors or preferences in another session. Give people controls for applicable persistent memory without requiring them to enter XR. | A person can inspect, correct and delete test memories. After expiry, the agent cannot recall them outside the declared scope. Check what happens when capabilities or retention change. |
| **LGIRS-1.8 · Current state** | Show what is pending, happening, complete or uncertain through accessible, timely cues. Keep a persistent record for people who missed an announcement. Distinguish a requested stop from confirmed cessation. | In a simulated delay, someone using nonvisual or non-audio access can recognise the change in time to act and later check whether it occurred. |
| **LGIRS-1.9 · Sources and evidence** | Give a route or object cue a source people can inspect, such as a dated venue plan, a current observation or a saved marker. Disclose material gaps and respect access limits. | Authorised users can identify what supports the cue and how fresh it is. A bystander or unauthorised collaborator cannot retrieve restricted spatial information through the explanation. |

### Governable

| Criterion | Design opportunity in XR | Proposed evidence |
| --- | --- | --- |
| **LGIRS-2.6 · Bounded authority** | Give the agent permission to move a private panel for this session without granting it authority to move the viewpoint, edit the shared room or share sensor data. Enforce the scope at the point of action. | Test expiry, a role change and a device switch. The agent stays within the authorised scope, including when one task is delegated to another service. Check effects on people who did not give it instructions. |
| **LGIRS-2.7 · Approval with real time to decide** | Before a consequential edit, offer a concise accessible preview with the target, effect and scope. Give people time to inspect, amend or refuse it, including through a companion device. | A person spots a seeded wrong target using their preferred route. Silence, a stale preview or an expired window leaves the proposed edit unapproved. |
| **LGIRS-2.8 · Stop, undo and handover** | Provide separate controls for stopping guidance, pausing immersion and leaving. Make the controls independent of the agent. Explain any changes already made and enable restoration, remedy or handover where feasible. | Measure when new actions stop, account for incomplete changes and verify what a participant can restore or transfer. Test loss of voice control as well as a live agent failure. |
| **LGIRS-2.9 · Right to another route** | Offer accessible direct controls and, as appropriate, a browser, companion or human-supported route. Compare the substantive outcome, access, cost, delay, privacy and control. | A participant who declines the agent can still do the essential task. Record any distinctive capabilities, such as embodied practice, and who loses access to them on another route. |

### Interpretable

| Criterion | Design opportunity in XR | Proposed evidence |
| --- | --- | --- |
| **LGIRS-3.6 · Intent and effects** | Before a commitment, explain the goal, the assumptions and whether the change affects a personal view, everyone in the room or a connected physical system. Mark any effect that cannot be undone. | Ask a person to predict what will change and who will see it. Check their explanation against the planned action and its actual effects. |
| **LGIRS-3.7 · Reasons and uncertainty** | Explain why a guide suggests an entrance or object, including relevant preferences, evidence and missing facts. Keep “shown in the plan” distinct from “verified at the venue today”. | Participants can identify the factors behind a recommendation and choose whether to rely on it when the evidence is stale or incomplete. |
| **LGIRS-3.8 · Honesty without manipulation** | Give a human-like guide a clearly stated role and credible limits. Let people decline or disengage without repeated pressure. Represent uncertainty even when the guide sounds assured. | Check how people interpret its identity, authority and claims. Observe whether declining a suggestion actually ends the intervention and preserves the direct route. |
| **LGIRS-3.9 · Challenge and remedy** | Offer a way to correct a misleading annotation or challenge a harmful action outside XR. Include people affected by the agent who never opened it. | A person can submit a concern without the original account, obtain a traceable response and reach a responsible human or service. Verify the remedy or explanation of its limits. |

### Robust

| Criterion | Design opportunity in XR | Proposed evidence |
| --- | --- | --- |
| **LGIRS-4.6 · Context and data integrity** | Bind scene claims and actions to the correct room, object, version and permissions. Preserve provenance and qualifications in summaries and exports. Keep personal observations separate from shared state. | A revised scene cannot turn an old observation into a current fact. Check that exports retain qualifications and omit data outside the allowed scope. |
| **LGIRS-4.7 · Resistance to attack** | Apply a threat model to shared scene content and agent actions. Enforce permissions in the service, and detect and contain unauthorised changes or disclosure attempts. | Using controlled fixtures, verify that room content cannot grant new authority, that protected state stays intact, and that the responsible service can recognise and contain a rejected action. |
| **LGIRS-4.8 · Failure and recovery** | Withdraw guidance that depends on a lost anchor. Keep the last confirmed state distinct from an uncertain effect. Fall back to direct controls, known venue information or human support. | Simulate tracking loss, a dropped connection and a partial shared edit. Test that further effects are contained, retries cannot silently duplicate changes, and people can recover or escalate. |
| **LGIRS-4.9 · Change and oversight continuity** | Recheck access and recovery after changes to models, prompts, device, tracking, integrations or oversight. Keep versioned behaviour expectations, named ownership and a working rollback or alternative. | Rerun key scenarios after a change, including preferences, input, stop and handover. Exercise rollback. Over time investigate whether the new behaviour changes people's confidence, skills or roles. |

### Satisfactory

| Criterion | Design opportunity in XR | Proposed evidence |
| --- | --- | --- |
| **LGIRS-5.6 · Useful outcome** | Establish what matters before choosing assistance. Someone may want to discover an artwork, practise a skill or influence a decision rather than reach a location quickly. | Observe whether the person achieved that purpose and could verify the result. Record cases where an action completed but the objective remained unmet or could not be checked. |
| **LGIRS-5.7 · Proportionate effort and restraint** | Let the guide wait, use a short cue or keep detail available for later. Compare with authored cues and direct controls. Assess avoidable processing and resource use in the actual deployment. | Compare effort, interruptions, waiting, correction, recovery and resource use for the same quality of outcome. Include abandoned attempts and people who choose the direct route. |
| **LGIRS-5.8 · Choice and quality of interaction** | Allow changes to pace, presentation, movement, assistance and delegation during a session. Someone can delegate a demanding movement while retaining creative judgement and expression. | Can people change the level of help, keep relevant state and reclaim control while continuing to participate in the way they intended? |
| **LGIRS-5.9 · Dignity and comparable experience** | Keep adjustments private where possible. Give people access to meaningful participation across routes without unnecessary disclosure, waiting or dependency. Consider others affected by the agent. | Compare control, privacy, opportunity and quality across relevant needs and routes. Include people who could not enter or had to leave, and check who gets to contribute and influence the result. |

## Worked applications

### A venue entrance in augmented reality

A visitor asks where to enter. The guide offers an alternative from a dated venue map and makes clear that it has no current lift status. The visitor chooses to inspect the source or continue with the venue's signs and staff support. If the tracking anchor becomes unavailable, the dependent marker is withdrawn and the remaining instructions identify only confirmed information. The model's interpretation cannot establish that it is safe to move. Physical safety and platform controls operate independently.

The design opportunity is to preserve informed route choice, especially after a change. Combine 1.8–1.9 and 3.7 for source, state and uncertainty, 2.6 and 2.8–2.9 for choice and recovery, 4.8 for failure handling, and 5.6 and 5.9 for suitability and dignity. Adapt T09, T16, T17 and T23. Observe whether someone can find a usable next step after a stale cue or tracking loss, understand which claim is uncertain and reach help without being required to disclose location. Use a controlled simulation for dangerous or unreliable conditions.

### A shared edit in a virtual design review

A participant using switch input asks to bring a sign closer. The agent shows a change to the participant's private view, with an explicit choice to propose a shared edit. The shared preview identifies the sign, model version and effects for others. Participants can inspect the proposal through either XR or a companion route. A concurrent edit invalidates the earlier preview and triggers a fresh review. Anyone affected can question the change outside the headset.

Here the opportunity is control and authorship without a demanding gesture. Combine 1.6, 2.6–2.9, 3.6 and 3.9 with 4.6 and 5.8–5.9. Adapt T05, T06, T20, T22 and T24. Ask whether someone can make a meaningful contribution before the decision closes, spot a deliberately wrong object, and stop or restore an action without losing their place. Check the agreed shared state and people's accounts of what happened separately.

### Returning to an immersive learning space

A learner takes a break and returns after the room has been updated. Their selected low-motion settings remain active. A short recap says what changed, what they had completed and what remains a suggestion. They can ask for a repeat, decline further prompts or continue with an accessible direct route. An instructor can help without gaining access to unrelated preferences or session memories.

The opportunity is continuity without taking over the learning task. Combine 1.7–1.8, 2.9, 3.8, 4.6 and 4.9 with 5.6–5.8. Adapt T02, T13–T15, T18 and T21. Test re-entry with stale context, failure of a preferred output and revoked memory permission. Observe whether the learner can locate the next step, make their own decision and identify when the agent should stay quiet. Return after a delay to assess whether the person can still use the experience and recall the skill it was designed to teach.

## How to use the crosswalk in a review

1. **Write the intended outcome and the people affected.** Include entry, switching modes, interruption, exit and what happens afterwards. Agree what a comparable experience means, including when immersion has value of its own.
2. **State the scope and the proposed design.** Identify agent role, authority, relevant data, devices, modalities, non-agent routes, and the people responsible for decisions and remedy. Select and justify applicable criteria. Use the [XR test programme][tests] to identify companion checks.
3. **Agree the evidence before testing.** Set independent minimums and meaningful thresholds. Compare a strong direct route and optional agent assistance on equivalent tasks. Include real access methods, varied contexts, and affected people who cannot use or choose to avoid the default. Keep technical, operational and participant evidence distinct.
4. **Record opportunity, actual outcome and experienced quality separately.** Compare what people had a fair chance to do, what happened, and how they judged the effort, dignity, comfort, control and value. Report serious harm, exclusion, privacy breach or unauthorised effects separately. Under the [LGIR+S evaluation guidance][evaluation], a serious shortfall for a tested group is **Not met** whatever the aggregate. Untested conditions remain **Not evaluated** and conflicting or insufficient results remain **Inconclusive**. Revisit after material changes.

A useful review record identifies the feature, task, people, devices and access routes, source revisions, agent role and permissions, criterion, proposed threshold, observed result, evidence, limitation, accountable owner and next review. Start with one consequential interaction. Trace what the person could perceive, decide and recover, then see whether they had the experience they came for.

[spec]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md
[evaluation]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/evaluation-and-claims.md
[handbook]: Inclusive_Design_Guidance_VR_XR_AR.md
[tests]: Inclusive_Design_Guidance_VR_XR_AR.md#15-test-programme-and-acceptance-criteria
