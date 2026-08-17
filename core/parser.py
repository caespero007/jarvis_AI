from automation.apps import launch


def execute(command: str):

    command = command.lower()

    if "open" in command:

        app = command.replace("open", "").strip()

        launch(app)

        return True

    return False