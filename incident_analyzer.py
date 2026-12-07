
logs = [
    "HikariPool - Connection is not available",
    "java.lang.OutOfMemoryError: Java heap space",
    "Connection refused: inventory-service",
    "HTTP 503 Service Unavailable",
    "PostgreSQL deadlock detected",
    "Request processing failed after 30 seconds"
]


def classify(log: str) -> str:
    log = log.lower()

    if "hikaripool" in log or "deadlock" in log:
        return "DATABASE_ERROR"

    if "outofmemoryerror" in log:
        return "MEMORY_ERROR"

    if "connection refused" in log:
        return "NETWORK_ERROR"

    if "503" in log:
        return "SERVICE_UNAVAILABLE"

    return "UNKNOWN"


for log in logs:
    print(f"Log: {log}")
    print(f"Category: {classify(log)}")
    print("-" * 40)

