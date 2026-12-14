# Agent governance crosswalk

Most AI governance frameworks were written for models that answer questions. Agents act: they call tools, hold memory, spend money and hand work to other agents. This repo takes twelve controls that matter for agents and checks how five sources treat each one: Singapore's Model AI Governance Framework for Agentic AI, the Australian AI Safety Institute report on multi agent systems, the OWASP Top 10 for Agentic Applications, the NIST AI Agent Standards Initiative and the EU AI Act. Each cell is scored as agent specific, general or silent, with a section reference. Given a short description of an agent, the script also returns the controls that apply to it and where each one comes from.

## Connection to the research

This is the applied side of "Governing the Swarm: Races, Agents and the Architecture of AI Oversight" (Rehman, 2026). The paper argues that law is built around the individual actor while agent populations produce harm that has no single author. The crosswalk makes the gap concrete. The only binding instrument in the set, the EU AI Act, is silent on five of the twelve controls and speaks only in general terms on the other seven. Everything written specifically for agents is voluntary. The controls where the law is silent are the ones that only exist once agents interact: identity, delegation, cascade containment and communication between agents.

## How to run

```
pip install -r requirements.txt
python agent_crosswalk.py
python agent_crosswalk.py cases/payments_dispute_agent.json
pytest
```

## Outputs

`outputs/coverage_heatmap.png` shows the twelve controls against the five sources. `outputs/gap_table.csv` ranks controls by how many sources cover them specifically. `outputs/controls_<case>.md` and the matching csv list the controls that apply to one agent with the reference for each. Two cases are included: a payments dispute agent that delegates, remembers and moves money, and a read only research assistant.

## How the mapping works

`data/frameworks.json` holds the sources and the controls. Each control has triggers. Limits on tools, identity, logging, testing and monitoring apply to any agent. Delegation control applies only if the agent delegates, cascade containment and communication security only in a multi agent setup, memory integrity only if the agent keeps memory, and so on. The script filters controls by trigger and drops sources that are silent.

## Accuracy note

The mapping reflects my reading of the published texts in December 2026. For the Singapore framework I read version 1.5 through section 2.3 and a summary of section 2.4. For the Australian report I read sections 1 to 4 only, so "silent" for that source means not found in those sections. The NIST initiative is a programme with deliverables still to come, so its silent cells mean not yet published. The levels are judgement calls. Check each reference against the current text before relying on it.

## Limitations

Twelve controls is a simplification, and scoring a whole document with three levels hides how detailed each one is. Sector rules, privacy law and contract law also govern agents and are not included. The list of sources will date quickly because this area is moving every few months.

Saif Rehman, MMAI, Smith School of Business, Queen's University
