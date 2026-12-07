# VR_XR_and_AR_Accessibility

Principles, approaches and methodologies for virtual, augmented and cross reality experiences.

## Overview

This repository is a practical knowledge base for designing, building, testing, and governing accessible and inclusive VR, XR, and AR experiences. It brings together guidance for product owners, industrial designers, interaction designers, content teams, engineers, researchers, procurement teams, and operators.

The materials in this repository are focused on creating experiences that preserve agency, comfort, recovery, and comparable value for disabled and non-disabled users across the full journey of a product or service.

## Included resources

### AGENTS.md

`AGENTS.md` is the repository instruction file for agents and AI systems working on immersive accessibility work. It captures:

- core principles for inclusive VR/XR/AR design
- domain terminology and scope
- design and research methodology
- barrier taxonomy and extended access concerns
- guidance by interaction area (physical ergonomics, input, movement, audio, visual access, cognition, AR, service design)
- acceptance testing and release gates
- governance and decision rules for agent behavior

This is optimized for LLM and agent consumption so that design, engineering, QA, and leadership work remains aligned with accessible practice.

### Inclusive_Design_Guidance_VR_XR_AR.md

This is the primary handbook document in the repository. It contains the detailed guidance, chapters, and test framework covering:

- evidence and scope
- design principles
- research and design methodology
- catalogue of barriers
- physical product and ergonomics guidance
- input and manipulation design
- movement, orientation, and comfort strategies
- visual and nonvisual access
- hearing, speech, and communication
- cognition, learning, and sensory experience
- AR and mixed reality requirements
- design redundancies and competing needs
- software architecture and service design
- performance, reliability, and measurement
- test programme and acceptance criteria
- safe sessions, release, and ongoing improvement
- worked example of an inclusive experience
- sources and evidence notes

### [Who gets to change the room? Designing accessible agentic XR with LGIR+S](Who_Gets_to_Change_the_Room_LGIR_S_XR.md)

Discussion paper on how people can explore, adapt and participate in XR with optional agent assistance. It includes six design hypotheses and a worked evaluation of a shared virtual space.

### LICENSE

The repository is distributed under the MIT License.

## Why this repository matters

XR experiences often fail not because of a single interaction, but because of the interaction between:

- hardware fit and ergonomics
- visual and nonvisual access
- motion comfort and orientation
- input alternatives and timing
- sensory load and cognitive demand
- service and environmental setup
- failure recovery and support

This repository treats accessibility as a product-system concern, not a final-stage polish step.

## Recommended usage

- Start with `AGENTS.md` for agent-facing rules and project conventions.
- Use [Applying LGIR+S to XR](Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md) to map agentic design opportunities to the 20 criteria and the handbook's test programme.
- Use `Inclusive_Design_Guidance_VR_XR_AR.md` for detailed standards, methods, barriers, and tests.
- Use the handbook as a design and QA reference during:
  - concept and procurement
  - prototyping
  - implementation
  - release validation
  - operations and iteration

## Focus areas

The repository supports work in:

- VR experience design
- XR environment and interaction design
- AR and mixed reality deployment
- accessibility and inclusive design research
- human factors and ergonomics
- service design and venue operations
- engineering QA and acceptance testing
- cross-disciplinary delivery and governance

## Repository structure

```text
.
├── AGENTS.md
├── Inclusive_Design_Guidance_VR_XR_AR.md
├── Who_Gets_to_Change_the_Room_LGIR_S_XR.md
├── LICENSE
└── README.md
```

## Summary

This repository provides a structured, evidence-informed foundation for inclusive VR, XR, and AR work. It combines practical principles, barrier catalogues, design techniques, and acceptance testing into a single resource for both human teams and AI agents.

## Sources

- [BBC XR Barriers Research](https://www.bbc.co.uk/accessibility/forproducts/xr/)
- [W3C XR Accessibility User Requirements](https://www.w3.org/TR/2021/NOTE-xaur-20210825/)
- [RNIB: two XR toolkits](https://www.rnib.org.uk/professionals/research-and-data/reports-and-insight/exploring-accessibility-in-xr-two-toolkits-to-support-universal-design-in-gaming-and-cultural-experiences/?googsrc=ai-uk)

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.
