
from BackEnd.commands import process_command


class AIEngine:

    def __init__(self):
        self.model_connected = False
        self.model_name = None

    def get_status(self):

        if self.model_connected:
            return f"Connected to local model: {self.model_name}"

        return "AI engine ready. Local model not connected."

    def generate_response(self, prompt: str) -> str:

        if not prompt.strip():
            return "Please give me a prompt."

        command = prompt.lower().strip()

        # SYSTEM STATUS
        if any(phrase in command for phrase in [
            "system status",
            "computer status",
            "cpu usage",
            "ram usage",
            "memory usage",
            "how much ram",
            "how much memory"
        ]):
            try:
                # Import inside the function to avoid circular imports.
                from server import get_system_data

                data = get_system_data()

                return (
                    f"System status is online. "
                    f"CPU usage is {data['cpu_percent']} percent. "
                    f"RAM usage is {data['ram_used_gb']} "
                    f"out of {data['ram_total_gb']} GB, "
                    f"which is {data['ram_percent']} percent."
                )

            except Exception:
                return "I cannot retrieve system information right now."

        # EXISTING COMMAND ENGINE
        return process_command(prompt)
