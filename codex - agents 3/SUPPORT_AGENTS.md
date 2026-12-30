# Support agent designs

`support_agents.py` contains three small, role-focused agents. Each method
returns an `AgentReply` with a customer-facing or operator-facing message,
structured action records, and an escalation or human-review marker.

## Roles and responsibilities

| Agent | Main work | Escalates or defers when |
| --- | --- | --- |
| `CustomerSupportAgent` | Looks up a customer and subscription, searches help content, opens a ticket, records issue metadata, and can send a status update. | Subscription is not active, the issue needs deeper technical work, or policy judgment is required. |
| `TechnicalSupportSpecialist` | Checks related incident records, runs diagnostic placeholders, and submits a proposed change to a test placeholder. | A change, test result, production action, or remote session needs authorized technical review. |
| `CustomerSupportManager` | Collects support metrics, team performance, and survey feedback; prepares an escalation summary and policy lookup. | Any customer remedy, policy interpretation, personnel decision, or operational change needs manager judgment. |

## Handoff flow

1. Customer Support captures the customer ID, issue, device details, and a
   contact channel if a progress update is wanted. It opens a ticket and can
   pass complex cases to Technical Support.
2. Technical Support investigates the case, records incident and diagnostic
   findings, and validates a proposed fix in a test environment. Findings can
   return to Customer Support for a customer update.
3. Customer Support Manager reviews escalations and service trends, using
   current policy and verified reporting data before deciding on changes.

## Integration points

All external and in-company systems are represented by replaceable functions
near the top of `support_agents.py`: customer profile and subscription lookup,
knowledge search, ticket creation, CRM updates, messaging, diagnostics,
incident search, testing, metrics, feedback, and policy retrieval. Their current
responses are explicitly simulated and must not be treated as real records,
measurements, advice, or completed actions.

To connect a real service, replace a function body with a client call that uses
the organization’s approved authentication and least-privilege access. Preserve
the existing return shape or update the agent and callers together. Keep secrets
outside source code. Add audit logging and error handling in each real adapter.

## Operating boundaries

- Remote access is not initiated. The technical agent only records that customer
  approval was supplied and points to an authorized provider integration.
- The agents do not deploy code, change a live account, issue refunds, or make
  policy exceptions.
- Technical findings and manager decisions are flagged for human review.
- Collect only the customer/device details needed for the ticket and follow the
  company retention and privacy rules when connecting storage.

## Quick start

```python
from support_agents import CustomerSupportAgent, TechnicalSupportSpecialist

frontline = CustomerSupportAgent()
reply = frontline.handle_inquiry("CUST-123", "Cannot sign in", device_info="Windows 11")
print(reply.message)
print(reply.actions)

specialist = TechnicalSupportSpecialist()
case = specialist.investigate("TICKET-DEMO-001", "Cannot sign in", device_info="Windows 11")
print(case.message)
```

The sample uses only Python’s standard library. Placeholder ticket IDs and
metrics are demonstrations, not connected-system results.
