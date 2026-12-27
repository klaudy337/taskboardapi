from datetime import datetime, timezone

def timenow():
    return datetime.now(timezone.utc)