# AI Study & Productivity Companion

A simple AI-based system that helps users improve their focus and productivity during study or work sessions. The system responds to the user's current state of mind and provides supportive messages and practical productivity suggestions.

## Features

- **State Recognition**: Supports 5 different user states (focused, distracted, tired, overwhelmed, motivated)
- **Supportive Messages**: Provides empathetic and encouraging responses
- **Productivity Suggestions**: Offers practical, actionable advice for each state
- **Simple Interface**: Easy-to-use text-based interaction
- **Rule-Based Logic**: No complex AI/ML - uses simple decision rules

## Project Structure

```
AI-study-companion/
├── study_companion.py    # Main AI companion application
├── test_companion.py     # Test suite for validation
└── README.md            # Project documentation
```

## How It Works

1. **User Input**: User selects their current study/work state
2. **AI Processing**: System uses predefined rules to match state to response
3. **Response Generation**: Provides supportive message + productivity suggestion
4. **Display**: Shows personalized advice to the user

## Usage

### Running the Companion

```bash
python study_companion.py
```

### Running Tests

```bash
python test_companion.py
```

## Supported States

| State | Description | Example Response |
|-------|-------------|------------------|
| **Focused** | User is in the zone | "Great! You're in the zone. Keep up the excellent work!" |
| **Distracted** | Having trouble concentrating | "It's okay, distractions happen. Let's get you back on track." |
| **Tired** | Feeling mentally/physically exhausted | "Your brain needs rest to perform well. Self-care is productive too." |
| **Overwhelmed** | Feeling stressed by workload | "Take a deep breath. Big tasks become manageable when broken into smaller steps." |
| **Motivated** | High energy and ready to work | "Fantastic energy! Channel this motivation into meaningful progress." |

## Example Interaction

```
=== AI Study & Productivity Companion ===
I'm here to support your learning and productivity journey!

Available states:
1. Focused
2. Distracted  
3. Tired
4. Overwhelmed
5. Motivated
0. Exit

How are you feeling right now? (Enter number or state name): 2

 It's okay, distractions happen. Let's get you back on track.
 Suggestion: Try the 2-minute rule: clear your workspace and put away distracting items. Then start with just 5 minutes of focused work.
```

## Learning Objectives

- Understanding basic AI decision-making systems
- Rule-based logic implementation
- User state management
- Empathetic response design
- Simple testing methodologies

## Technical Details

- **Language**: Python 3
- **Dependencies**: None (uses only standard library)
- **Architecture**: Object-oriented design with state mapping
- **Testing**: Comprehensive test suite included

## Future Enhancements

- Add more nuanced states
- Include time-based suggestions
- Add progress tracking
- Implement user preferences
- Create web interface