# Controls for agent: payments_dispute_agent

Agent at a card network that reads a cardholder dispute, pulls transaction records, asks a merchant side agent for evidence and issues a provisional refund.

Attributes: delegates, memory, multi_agent, user_facing, third_party_tools, acts_externally, spends_money

## Limits on tools and permissions

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.1.2 and s. 2.3.1): Least privilege access to tools and data, with access controls at the tool layer.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.3): Delegation scope attenuation: permissions shrink as tasks are handed down.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI02, ASI05): Tool misuse and unexpected code execution are mitigated by narrow tool scopes and sandboxing.

NIST AI Agent Standards Initiative (agent specific, NCCoE concept paper): Authorization controls for agents that reach data sets, tools and applications.

## Agent identity bound to a human principal

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.1.2): Agent identities tied to a supervising agent, a human user or a department.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.3): Identity infrastructure with principal binding, integrated with organisational access management.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI03): Identity and privilege abuse: avoid shared, borrowed or long lived credentials.

NIST AI Agent Standards Initiative (agent specific, NCCoE concept paper): Applying identity standards to software agents is the first deliverable.

## Human approval checkpoints

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.2.2): Approval at defined checkpoints for high stakes, irreversible and outlier actions, plus thresholds users can set.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.3): Per step authorisation, reviewer capacity thresholds and risk tiered triaging to avoid oversight saturation.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI09): Human agent trust exploitation: approvals can be manipulated through misleading summaries.

EU AI Act (Regulation 2024/1689) (general, Art. 14): Human oversight for high risk systems, written for systems in general.

## Control of delegation to sub agents

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.1.2): Covers recursive delegation and caps an agent's permissions at those of the authorising human.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.3): Confused deputy and orphaned sub agents are named risks; controls include scope attenuation and time bounded agent lifespan.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI03, ASI10): Privilege inheritance and rogue agents acting outside policy.

NIST AI Agent Standards Initiative (agent specific, NCCoE concept paper): Authorization for agents acting on behalf of users is in scope.

## Logging of the execution chain

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 1.1.1 and s. 2.2.2): Logging and monitoring are listed as a core component of an agent, with alerts on logged events.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.3): Execution chain logging is treated as foundational, to prevent causal and principal attribution failure.

OWASP Top 10 for Agentic Applications 2026 (agent specific, Design principles): Observability is one of the two first principles alongside least agency.

EU AI Act (Regulation 2024/1689) (general, Art. 12, Art. 19): Automatic logging for high risk systems, without reference to chains of agents.

## Testing before deployment

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.3.2): Stress testing across scenarios covering task execution, policy compliance, tool calling and robustness.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.2): Names the single agent evaluation gap: testing agents one at a time misses multi agent behaviour. Recommends adversarial red teaming.

OWASP Top 10 for Agentic Applications 2026 (general, Mitigations): Threat modelling against the ten categories before deployment.

NIST AI Agent Standards Initiative (agent specific, Research pillar): Security evaluations for agents are planned.

EU AI Act (Regulation 2024/1689) (general, Art. 9, Art. 15): Risk management testing and accuracy, robustness and cybersecurity for high risk systems.

## Monitoring while running

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.2.2 and s. 2.3.3): Automated real time monitoring and continuous monitoring through the lifecycle, including override rates as a check on automation bias.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.2): Anomaly detection on intermediate outputs and trace analysis tools for reviewers.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI10): Behavioural monitoring to catch agents that drift outside policy while looking legitimate.

EU AI Act (Regulation 2024/1689) (general, Art. 72, Art. 26(5)): Post market monitoring by providers and monitoring by deployers.

## Containment of cascading failures

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 1.2.3, s. 2.1.2, s. 2.3.1): Describes cascading effects; controls include taking agents offline, limiting scope of impact and rate limits.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.2 and s. 4.3): Rollback to last known good state, recursive shutdown, population and resource caps, model diversification against monoculture.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI08): Cascading failures are a named category.

## Security of communication between agents

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 1.2.1 and s. 2.3.1): Protocol risks, whitelisting of MCP servers and controls on multi agent interaction.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.2.1): Structured handoffs, explicit role specification and provenance on shared artefacts.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI07): Insecure inter agent communication: spoofing, tampering and replay.

NIST AI Agent Standards Initiative (agent specific, Protocols pillar): Open protocols for interoperable and secure agents are a stated pillar.

## Integrity of memory and context

Singapore Model AI Governance Framework for Agentic AI (general, s. 2.1.1 and s. 2.3.1): Memory poisoning is named as a threat but has no dedicated section; limiting shared memory is mentioned.

Australia AISI Risks and Controls for Multi Agent Systems (agent specific, s. 4.2): Context leakage and shared understanding drift, with context isolation and limits on interaction history.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI06): Memory and context poisoning is a named category.

EU AI Act (Regulation 2024/1689) (general, Art. 15(4) and (5)): Robustness against data poisoning and feedback loops, written for models in general.

## Third party components and supply chain

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.1.1 and s. 2.2.1): Risks from external party agents and allocation of obligations across the agentic value chain.

Australia AISI Risks and Controls for Multi Agent Systems (general, s. 1.3): The whole report concerns agents crossing organisational boundaries, but the sections read here do not set vendor controls.

OWASP Top 10 for Agentic Applications 2026 (agent specific, ASI04): Agentic supply chain vulnerabilities, including components discovered at runtime.

EU AI Act (Regulation 2024/1689) (general, Art. 25): Responsibilities along the AI value chain.

## Transparency to end users

Singapore Model AI Governance Framework for Agentic AI (agent specific, s. 2.4): Tell users the agent's range of actions, data access and their own responsibilities, and give a human contact.

EU AI Act (Regulation 2024/1689) (general, Art. 50): People must be told when they interact with an AI system.
