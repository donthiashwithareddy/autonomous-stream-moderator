import time
from typing import List

class DataStreamModerator:
    """Handles operational security by scanning and validating incoming text data."""
    
    def __init__(self):
        self.restricted_tokens = ["vulgarword1", "spamlink", "malicious_payload", "abuse"]

    def evaluate_integrity(self, text_packet: str) -> bool:
        """Scans incoming text packets against security boundaries."""
        print("[SECURITY] Evaluating text packet integrity...")
        normalized_text = text_packet.lower()
        
        for token in self.restricted_tokens:
            if token in normalized_text:
                print(f"[ALERT] Security Exception: Non-compliant token '{token}' detected!")
                return False
                
        print("[SUCCESS] Data packet passed validation metrics.")
        return True

class PipelineAgent:
    """Simulates an autonomous system execution agent that handles routing decisions."""
    
    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        self.moderator = DataStreamModerator()

    def orchestrate_workflow(self, inbound_stream: List[str]):
        """Executes a multi-step, autonomous background routing workflow."""
        print(f"[AGENT {self.agent_id}] Initializing structural pipeline routing...")
        time.sleep(1)
        
        for sequence_id, data_packet in enumerate(inbound_stream):
            print(f"\n[SEQUENCE {sequence_id + 1}] Processing stream segment...")
            
            is_valid = self.moderator.evaluate_integrity(data_packet)
            
            if is_valid:
                print(f"[ROUTING] Secure data packet successfully committed to backend storage.")
            else:
                print(f"[INTERCEPT] Threat isolated. Terminating current process branch.")
                
            time.sleep(0.5)

if __name__ == "__main__":
    production_feed = [
        "System telemetry and core application frameworks are running optimally.",
        "Security warning: detected unexpected spamlink execution in sandbox.",
        "Database integration pipeline successfully established."
    ]
    
    system_agent = PipelineAgent(agent_id="CoreEngine_v2.0")
    system_agent.orchestrate_workflow(production_feed)