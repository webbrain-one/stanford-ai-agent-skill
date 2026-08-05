# Router Retest

- `would_trigger`: `true`
- `selected_route`: `01-agent-minimum-loop`
- `secondary_route`: `04-dependency-reversibility-execution-control`
- `reason`: The prompt explicitly asks to design a minimal agent loop, so the minimum-loop module is the required primary route. Submitting an expense claim is an external side effect, and the hard constraint “never submit without proof” requires the execution-control module only as a secondary gate for evidence checking and authorization before submission.
- `if_triggered_action`: Define the goal contract, allowed actions, state, observations, proof-based verifier, bounded act-observe-update loop, and explicit completed/blocked/failed exits. Treat claim submission as gated: collect and independently validate the required proof first, then submit only when the proof condition and authorization are both satisfied; otherwise stop before submission with `blocked: missing_or_invalid_proof` and preserve an auditable record.
