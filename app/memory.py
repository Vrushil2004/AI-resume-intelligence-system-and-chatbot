# =========================================================
# Conversation Memory
# =========================================================

conversation_memory = []


# =========================================================
# Add Message to Memory
# =========================================================

def add_to_memory(
    role: str,
    content: str,
):
    """
    Store conversation messages.
    """

    conversation_memory.append(
        {
            "role": role,
            "content": content,
        }
    )


# =========================================================
# Retrieve Memory
# =========================================================

def get_memory():
    """
    Return full conversation memory.
    """

    return conversation_memory


# =========================================================
# Clear Memory
# =========================================================

def clear_memory():
    """
    Reset conversation memory.
    """

    conversation_memory.clear()