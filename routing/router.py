def should_escalate(context, query):
    if not context:
        return True
    
    if len(context) < 30:
        return True

    # simple intent detection
    if "price" in query or "complex" in query:
        return True

    return False