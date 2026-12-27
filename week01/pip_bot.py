"""Creating tiny fake support bot with deliberate bugs, for practice."""

def answer(question):

    q = question.lower()
    if "money back" in q:
        return "Sure! You have 60 days to get your money back."
    if "refund" in q:
        return "You can request a refund within 30 days."
    if "where is my order" in q:
        return "Your order will arrive Tomorrow."
    if "ship" in q:
        return "Standard shipping takes 3 to 5 days."
    return  "I'm not sure. Let me connect you to a person."
