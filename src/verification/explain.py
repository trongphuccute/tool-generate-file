from src.verification.result import VerificationResult


def explain(result: VerificationResult) -> str:
    if result.passed:
        return "✅ All compliance checks passed."

    lines = ["❌ Verification failed:"]
    for err in result.errors:
        lines.append(f"- [{err.code}] {err.message}")

    return "\n".join(lines)
