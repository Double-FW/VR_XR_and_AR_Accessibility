# VR_XR_and_AR_Accessibility

Use the [human-readable catalogue](navigation/Human_Readable_Catalogue.md) to locate owning guidance and evidence routes. It is a navigation aid, not independent evidence or a record of executed tests; use the canonical sources at the same revision. It is outside the curated dataset export.

Principles, approaches and methodologies for virtual, augmented and cross-reality experiences.

## Overview

This repository is a practical knowledge base for designing, building, testing, and governing accessible and inclusive VR, XR, and AR experiences. It brings together guidance for product owners, industrial designers, interaction designers, content teams, engineers, researchers, procurement teams, and operators.

The materials focus on experiences that preserve agency, comfort, recovery, and comparable value for disabled and non-disabled users across the full journey of a product or service.

## Included resources

### `AGENTS.md`

Repository instructions for agents and AI systems working on this knowledge base and on immersive accessibility tasks. It covers evidence use, task routing, inclusive XR principles, research and verification practices, agent authority, and repository change practices.

### `Inclusive_Design_Guidance_VR_XR_AR.md`

The primary handbook, with detailed guidance, evidence notes, barriers, design methods, and proposed tests covering physical products and ergonomics, input, movement, visual and nonvisual access, hearing and communication, cognition, AR/MR, software and service design, performance, and release.

### `Designing_accessible_agentic_XR.md`

Discussion paper proposing six design hypotheses and a comparative pilot for optional agent assistance in XR.

### `Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md`

Crosswalk mapping 20 candidate LGIR+S criteria to XR design opportunities and proposed evidence, with worked applications and review guidance.

### `LICENSE`

The repository is distributed under the MIT License.

## Why this repository matters

XR experiences can fail through the interaction of hardware fit and ergonomics, visual and nonvisual access, motion comfort and orientation, input alternatives and timing, sensory load and cognitive demand, service and environmental setup, and failure recovery and support. This repository treats accessibility as a product-system concern, not a final-stage polish step.

## Recommended usage

- Start with `AGENTS.md` for agent-facing rules and project conventions.
- Use [Applying LGIR+S to XR](Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md) to map agentic design opportunities to the 20 criteria and the handbook's test programme.
- Use [Designing accessible agentic XR](Designing_accessible_agentic_XR.md) for design hypotheses and the proposed comparative pilot.
- Use [the handbook](Inclusive_Design_Guidance_VR_XR_AR.md) for detailed guidance, evidence, barriers, and tests.
- Use the handbook as a design and QA reference during concept and procurement, prototyping, implementation, release validation, operations, and iteration.

## Focus areas

- VR experience design
- XR environment and interaction design
- AR and mixed reality deployment
- Accessibility and inclusive design research
- Human factors and ergonomics
- Service design and venue operations
- Engineering QA and acceptance testing
- Cross-disciplinary delivery and governance

## Repository structure

```text
.
├── AGENTS.md
├── Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md
├── Designing_accessible_agentic_XR.md
├── Inclusive_Design_Guidance_VR_XR_AR.md
├── LICENSE
├── README.md
├── barriers.yaml
├── sources.yaml
├── tests.yaml
├── huggingface/
├── scripts/
└── tests/
```

The YAML files provide machine-readable sources, barriers, and tests. The directories contain Hugging Face-related resources, scripts, and tests.

## Sources

- [BBC XR Barriers Research](https://www.bbc.co.uk/accessibility/forproducts/xr/)
- [W3C XR Accessibility User Requirements](https://www.w3.org/TR/2021/NOTE-xaur-20210825/)
- [RNIB: two XR toolkits](https://www.rnib.org.uk/professionals/research-and-data/reports-and-insight/exploring-accessibility-in-xr-two-toolkits-to-support-universal-design-in-gaming-and-cultural-venues/)

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology, and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

A special mention should go to Jamie Knight, a British web developer, public speaker, and accessibility specialist widely recognized for his advocacy in digital inclusion and neurodiversity, including his work at the BBC. An autistic self-advocate, he frequently shares practical insights on building accessible technology and inclusive workplaces while accompanied by his well-known plush companion, Lion. Through his writing, talks, and consultancy, he continues to help organizations design more user-friendly experiences for everyone. His XR Barriers research was key resource in the development of this repo. https://www.bbc.co.uk/accessibility/forproducts/xr 


## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content, and services. Its public repositories provide practical guidance for people and AI-assisted workflows.
