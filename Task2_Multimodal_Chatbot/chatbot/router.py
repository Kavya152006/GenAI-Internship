def get_route(choice):
    """
    Returns the chatbot action based on user choice.
    """

    routes = {
        "1": "text_chat",
        "2": "image_analysis",
        "3": "image_generation",
        "4": "exit"
    }

    return routes.get(choice, "invalid")