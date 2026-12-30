"""Three role-based customer support agents with replaceable dummy integrations.

The functions in the integrations section are safe local placeholders. Replace
their bodies with authenticated company APIs before using these agents in
production. The agents do not send customer messages or change production data.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


# ---------------------------------------------------------------------------
# Dummy integrations: stable interfaces for systems that are not connected yet
# ---------------------------------------------------------------------------

def get_customer_profile(customer_id: str) -> dict[str, Any]:
    return {"customer_id": customer_id, "name": "Sample Customer", "plan": "standard"}


def get_subscription(customer_id: str) -> dict[str, Any]:
    return {"customer_id": customer_id, "status": "active", "plan": "standard"}


def search_knowledge_base(query: str) -> list[dict[str, str]]:
    return [{"title": "Basic troubleshooting", "snippet": f"Suggested guidance for: {query}"}]


def create_support_ticket(customer_id: str, summary: str, details: str,
                          priority: str = "normal") -> dict[str, Any]:
    return {"ticket_id": "TICKET-DEMO-001", "customer_id": customer_id,
            "summary": summary, "details": details, "priority": priority,
            "status": "open"}


def update_customer_record(customer_id: str, fields: dict[str, Any]) -> dict[str, Any]:
    return {"customer_id": customer_id, "updated_fields": fields, "status": "simulated"}


def send_customer_update(destination: str, message: str) -> dict[str, str]:
    return {"status": "simulated", "destination": destination, "message": message}


def run_diagnostics(issue: str, device_info: str = "unknown") -> dict[str, Any]:
    return {"status": "simulated", "issue": issue, "device_info": device_info,
            "observations": ["No live diagnostic system is connected."]}


def search_incidents(query: str) -> list[dict[str, str]]:
    return [{"incident_id": "INC-DEMO-001", "summary": f"Example incident related to {query}"}]


def run_test(scenario: str) -> dict[str, Any]:
    return {"status": "simulated", "scenario": scenario, "passed": None}


def get_support_metrics(period: str = "last_30_days") -> dict[str, Any]:
    return {"period": period, "tickets": None, "first_response_time": None,
            "resolution_time": None, "csat": None, "source": "dummy integration"}


def get_team_performance(period: str = "last_30_days") -> list[dict[str, Any]]:
    return [{"period": period, "data": "Connect the team performance system."}]


def get_survey_feedback(period: str = "last_30_days") -> list[dict[str, Any]]:
    return [{"period": period, "data": "Connect the survey platform."}]


def get_policy(topic: str) -> dict[str, str]:
    return {"topic": topic, "content": "Policy source not connected; verify with an authorized manager."}


# ---------------------------------------------------------------------------
# Shared types and agents
# ---------------------------------------------------------------------------

@dataclass
class AgentReply:
    message: str
    actions: list[dict[str, Any]] = field(default_factory=list)
    escalation: str | None = None
    needs_human_review: bool = False


class CustomerSupportAgent:
    """First-line intake, safe basic guidance, ticketing, and customer updates."""

    def handle_inquiry(self, customer_id: str, issue: str, *,
                       device_info: str = "not provided",
                       contact: str | None = None) -> AgentReply:
        profile = get_customer_profile(customer_id)
        subscription = get_subscription(customer_id)
        articles = search_knowledge_base(issue)
        ticket = create_support_ticket(customer_id, issue, device_info)
        update_customer_record(customer_id, {"latest_issue": issue, "ticket_id": ticket["ticket_id"]})
        guidance = articles[0]["snippet"] if articles else "A specialist will review the issue."
        actions: list[dict[str, Any]] = [
            {"type": "profile_lookup", "result": profile},
            {"type": "subscription_lookup", "result": subscription},
            {"type": "ticket_created", "result": ticket},
        ]
        if contact:
            actions.append({"type": "customer_update", "result": send_customer_update(
                contact, f"We’ve logged your issue as {ticket['ticket_id']}. {guidance}")})
        return AgentReply(
            message=f"I’ve recorded this as {ticket['ticket_id']}. {guidance}",
            actions=actions,
            needs_human_review=subscription.get("status") != "active",
        )

    def escalate(self, ticket_id: str, reason: str) -> AgentReply:
        return AgentReply(f"Ticket {ticket_id} is ready for specialist review: {reason}",
                          escalation="technical_support")


class TechnicalSupportSpecialist:
    """Investigates complex issues and proposes tested, auditable next steps."""

    def investigate(self, ticket_id: str, issue: str, *,
                    device_info: str = "unknown", customer_approved_remote_access: bool = False) -> AgentReply:
        if not issue.strip():
            return AgentReply("Please provide the issue details before investigation.",
                              needs_human_review=True)
        incidents = search_incidents(issue)
        diagnostics = run_diagnostics(issue, device_info)
        actions: list[dict[str, Any]] = [
            {"type": "related_incidents", "result": incidents},
            {"type": "diagnostics", "result": diagnostics},
        ]
        if customer_approved_remote_access:
            actions.append({"type": "remote_access", "result":
                            "Approval noted; connect an authorized remote desktop provider."})
        else:
            actions.append({"type": "remote_access", "result": "Not started; customer approval is required."})
        return AgentReply(
            message=(f"Investigation notes for {ticket_id}: diagnostics and related incidents "
                     "are recorded. Confirm the findings in the authorized test environment "
                     "before applying a change."),
            actions=actions,
            needs_human_review=True,
        )

    def validate_fix(self, ticket_id: str, proposed_change: str, test_scenario: str) -> AgentReply:
        result = run_test(test_scenario)
        return AgentReply(
            message=(f"The proposed change for {ticket_id} was submitted to the test placeholder. "
                     "A real test result is required before deployment."),
            actions=[{"type": "test", "change": proposed_change, "result": result}],
            needs_human_review=True,
        )


class CustomerSupportManager:
    """Reviews service performance, escalations, and improvement opportunities."""

    def review_operations(self, period: str = "last_30_days") -> AgentReply:
        metrics = get_support_metrics(period)
        performance = get_team_performance(period)
        feedback = get_survey_feedback(period)
        return AgentReply(
            message=(f"Prepared a support operations review for {period}. "
                     "The connected systems must supply real metrics before decisions are made."),
            actions=[
                {"type": "support_metrics", "result": metrics},
                {"type": "team_performance", "result": performance},
                {"type": "customer_feedback", "result": feedback},
            ],
            needs_human_review=True,
        )

    def review_escalation(self, ticket_id: str, complaint: str, policy_topic: str) -> AgentReply:
        policy = get_policy(policy_topic)
        return AgentReply(
            message=(f"Escalation {ticket_id} is summarized for manager review. "
                     "Confirm the applicable policy and customer remedy with an authorized person."),
            actions=[{"type": "complaint", "summary": complaint}, {"type": "policy_lookup", "result": policy}],
            escalation="manager_review",
            needs_human_review=True,
        )


AGENTS: dict[str, object] = {
    "customer_support": CustomerSupportAgent(),
    "technical_support": TechnicalSupportSpecialist(),
    "support_manager": CustomerSupportManager(),
}


def get_agent(name: str) -> object:
    """Return an agent by key: customer_support, technical_support, support_manager."""
    try:
        return AGENTS[name]
    except KeyError as exc:
        raise ValueError(f"Unknown agent {name!r}; choose one of {', '.join(AGENTS)}") from exc
