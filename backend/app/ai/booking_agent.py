def is_booking_intent(msg: str):
    keywords = ["electrician", "repair", "fan", "wiring", "socket", "light", "short circuit"]
    return any(k in msg.lower() for k in keywords)


def is_cancel_intent(msg: str):
    keywords = ["cancel", "remove booking", "delete booking"]
    return any(k in msg.lower() for k in keywords)


def detect_service_type(msg: str):
    msg = msg.lower()

    if "fan" in msg:
        return "Fan Service"
    if "wiring" in msg:
        return "Wiring Service"
    if "socket" in msg:
        return "Socket Repair"
    if "light" in msg:
        return "Lighting Service"

    return "General Electrical Service"