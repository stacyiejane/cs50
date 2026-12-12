def study_plan(language: str, minutes: int) -> str:
    return f"Today's goal: {minutes} minutes of {language}!"

message: str = study_plan("French", 30)
print(message)