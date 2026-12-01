import subprocess

ALLOWED_COMMANDS = {
    "status": ["uptime"],
    "files": ["ls", "-la"],
    "date": ["date"]
}

def run_command(command: str) -> str:
    clean_cmd = command.strip().lower()
    if clean_cmd not in ALLOWED_COMMANDS:
        raise ValueError(f"Acceso denegado: comando '{command}' no autorizado.")

    result = subprocess.run(
        ALLOWED_COMMANDS[clean_cmd],
        shell=False,
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout

if __name__ == "__main__":
    user_command = input("Enter a command (status / files / date): ")
    try:
        print(run_command(user_command))
    except ValueError as err:
        print(f"[BLOQUEADO] {err}")
