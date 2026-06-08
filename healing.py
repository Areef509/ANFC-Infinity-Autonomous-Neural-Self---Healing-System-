import os

def execute(action):

    print("Healing:", action)

    if action == "cleanup_disk":
        os.system("del /q/f/s %TEMP%\\*")

    elif action == "restart_service":
        os.system("echo Restarted service")

    elif action == "clear_cache":
        os.system("echo Cache cleared")

    elif action == "scale_service":
        os.system("echo Service scaled")

    elif action == "restart_network":
        os.system("echo Network restarted")

    else:
        pass

    return True