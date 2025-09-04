def generate_response(user_input: str) -> str:
    user_input = user_input.lower()

    if "sad" in user_input or "depressed" in user_input:
        return "I'm sorry to hear that. It might help to talk with a trusted friend or a mental health professional."
    elif "anxious" in user_input or "stress" in user_input:
        return "I understand that feeling anxious is tough. Have you tried deep breathing or grounding exercises?"
    else:
        return "I’m here to listen. Can you tell me a bit more about how you’re feeling?"
