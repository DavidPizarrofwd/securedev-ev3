import os
def run_command(command):
os.system(command)
if __name__ == "__main__":
    user_command = input("Enter a command: ")
    run_command(user_command)
