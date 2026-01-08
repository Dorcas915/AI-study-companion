#!/usr/bin/env python3
"""
Simple AI Study & Productivity Companion
A rule-based system that provides supportive messages and productivity suggestions
based on the user's current state of mind.
"""

class StudyCompanion:
    def __init__(self):
        self.states = {
            "focused": {
                "message": "Great! You're in the zone. Keep up the excellent work!",
                "suggestion": "Set a timer for 25-30 minutes and maintain this momentum. Take a short break when it goes off."
            },
            "distracted": {
                "message": "It's okay, distractions happen. Let's get you back on track.",
                "suggestion": "Try the 2-minute rule: clear your workspace and put away distracting items. Then start with just 5 minutes of focused work."
            },
            "tired": {
                "message": "Your brain needs rest to perform well. Self-care is productive too.",
                "suggestion": "Take a 10-15 minute break. Try some light stretching, drink water, or step outside for fresh air."
            },
            "overwhelmed": {
                "message": "Take a deep breath. Big tasks become manageable when broken into smaller steps.",
                "suggestion": "Write down 3 small tasks you can complete in the next hour. Focus on just one at a time."
            },
            "motivated": {
                "message": "Fantastic energy! Channel this motivation into meaningful progress.",
                "suggestion": "Tackle your most challenging or important task first while your energy is high."
            }
        }
    
    def get_response(self, state):
        """Generate response based on user's current state"""
        state = state.lower().strip()
        if state in self.states:
            return self.states[state]
        return {
            "message": "I understand you're going through something. Every feeling is valid.",
            "suggestion": "Take a moment to breathe and identify what you need right now."
        }
    
    def display_states(self):
        """Show available states to user"""
        print("\nAvailable states:")
        for i, state in enumerate(self.states.keys(), 1):
            print(f"{i}. {state.capitalize()}")
    
    def run(self):
        """Main interaction loop"""
        print("=== AI Study & Productivity Companion ===")
        print("I'm here to support your learning and productivity journey!")
        
        while True:
            print("\n" + "="*50)
            self.display_states()
            print("0. Exit")
            
            choice = input("\nHow are you feeling right now? (Enter number or state name): ").strip()
            
            if choice == "0" or choice.lower() == "exit":
                print("\nTake care! Remember, every small step counts. 🌟")
                break
            
            # Handle numeric input
            if choice.isdigit():
                states_list = list(self.states.keys())
                choice_num = int(choice) - 1
                if 0 <= choice_num < len(states_list):
                    state = states_list[choice_num]
                else:
                    print("Invalid choice. Please try again.")
                    continue
            else:
                state = choice
            
            response = self.get_response(state)
            
            print(f"\n💭 {response['message']}")
            print(f"💡 Suggestion: {response['suggestion']}")
            
            input("\nPress Enter to continue...")

def main():
    companion = StudyCompanion()
    companion.run()

if __name__ == "__main__":
    main()