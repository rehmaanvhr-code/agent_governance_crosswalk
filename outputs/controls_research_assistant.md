# Controls for agent: research_assistant

Single agent that searches internal documents and drafts a summary for an analyst. It cannot send, buy or change anything.

Attributes: 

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
