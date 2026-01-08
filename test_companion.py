#!/usr/bin/env python3
"""
Test suite for the AI Study & Productivity Companion
Tests all user states and validates appropriate responses.
"""

from study_companion import StudyCompanion

def test_all_states():
    """Test responses for all predefined states"""
    companion = StudyCompanion()
    
    print("=== Testing AI Study Companion ===\n")
    
    test_states = ["focused", "distracted", "tired", "overwhelmed", "motivated"]
    
    for state in test_states:
        print(f"Testing state: {state.upper()}")
        response = companion.get_response(state)
        print(f"Message: {response['message']}")
        print(f"Suggestion: {response['suggestion']}")
        print("-" * 60)
    
    # Test invalid state
    print("Testing INVALID state:")
    response = companion.get_response("confused")
    print(f"Message: {response['message']}")
    print(f"Suggestion: {response['suggestion']}")
    print("-" * 60)

def test_case_sensitivity():
    """Test that the system handles different cases correctly"""
    companion = StudyCompanion()
    
    print("\n=== Testing Case Sensitivity ===")
    
    test_cases = ["FOCUSED", "Distracted", "  tired  ", "OverWhelmed"]
    
    for case in test_cases:
        response = companion.get_response(case)
        print(f"Input: '{case}' -> Valid response: {bool(response['message'])}")

def run_tests():
    """Run all tests"""
    test_all_states()
    test_case_sensitivity()
    print("\n All tests completed!")

if __name__ == "__main__":
    run_tests()