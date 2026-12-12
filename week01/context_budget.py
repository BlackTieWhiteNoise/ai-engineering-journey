
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")


def count_tokens(text: str) -> int:
    return len(encoding.encode_ordinary(text))


def render_prompt(instructions: str, logs: list[str]) -> str:
    return instructions + "\n\nLogs:\n" + "\n".join(logs)


def fit_logs(
    logs: list[str],
    instructions: str,
    context_limit: int,
    reserved_output: int,
    safety_margin: int = 100
) -> tuple[list[str], int]:

    if min(context_limit, reserved_output, safety_margin) < 0:
        raise ValueError("Negative token budget")

    input_budget = (
        context_limit
        - reserved_output
        - safety_margin
    )

    if count_tokens(render_prompt(instructions, [])) > input_budget:
        raise ValueError("Insufficient context budget")

    selected = []

    # Prioritize recent logs, but preserve chronological order.
    for log in reversed(logs):
        candidate = [log] + selected

        prompt = render_prompt(instructions, candidate)

        if count_tokens(prompt) > input_budget:
            break

        selected = candidate

    dropped = len(logs) - len(selected)

    return selected, dropped


if __name__ == "__main__":

    instructions = (
        "Analyze application logs and identify "
        "possible causes of the incident."
    )

    logs = [
        f"Event {i}: ERROR inventory-service "
        "HikariPool connection timeout after 30000ms"
        for i in range(100)
    ]

    selected, dropped = fit_logs(
        logs=logs,
        instructions=instructions,
        context_limit=1000,
        reserved_output=200,
        safety_margin=100
    )

    prompt = render_prompt(instructions, selected)
    total = count_tokens(prompt)

    print(f"Original logs: {len(logs)}")
    print(f"Selected logs: {len(selected)}")
    print(f"Dropped logs: {dropped}")
    print(f"Input tokens: {total}")

    assert total + 200 + 100 <= 1000
    assert len(selected) + dropped == len(logs)

    print("Budget validation passed")

