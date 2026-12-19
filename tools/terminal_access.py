import re
import shlex
import subprocess

DANGEROUS = [r'sudo', r'rm\s+-rf', r'chmod\s+777']

class TerminalAccess:
    """This class is used for handling DANGEROUS commands."""

    def is_DANGEROUS(self, cmd: str) -> bool:
        """To check if the command is dangerous.
        
        ARGS:
            cmd: The command to check.
        """
        return any(re.search(p, cmd) for p in DANGEROUS)

    def popup_approval(self, cmd: str) -> bool:
        """To show a popup for approval to run a DANGEROUS command.
        
        ARGS:
            cmd: The command to run.
        """
        result = subprocess.run([
            "zenity", "--question",
            "--title=Siri Approval",
            f"--text=Run: {cmd}?",
        ])
        return result.returncode == 0
    
    def popup_password(self) -> str:
        """To show a popup for password input."""
        result = subprocess.run(
            [
            "zenity", "--password",
            "--title=SUDO Password",
            "--text=Enter your SUDO password:",
            ],
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            return None
        return result.stdout.strip()

    def run_command(self, cmd: str) -> str:
        """To run a command with approval if it is DANGEROUS.
        
        ARGS:
            cmd: The command to run.
        """
        if self.is_DANGEROUS(cmd):
            if not self.popup_approval(cmd):
                return "Denied"

            if 'sudo' in cmd:
                pwd = self.popup_password()

                if not pwd:
                    return "Password cancelled"

                result = subprocess.run(
                    ["sudo", "-S"] + shlex.split(cmd)[1:],
                    input=pwd + "\n",
                    capture_output=True,
                    text=True,
                    shell=True
                )
            else:
                result = subprocess.run(shlex.split(cmd), shell=True, capture_output=True, text=True)
        else:
            result = subprocess.run(shlex.split(cmd), shell=True, capture_output=True, text=True)

        if result.returncode == 0:
            return result.stdout.strip()

        return "Error"

if __name__=="__main__":
    Terminal = TerminalAccess()
    result = Terminal.run_command("sudo echo hi")
    print(result)