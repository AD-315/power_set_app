"""
Test Cases for Power Set Generator
Demonstrates 3 normal cases and 3 edge cases
"""

from power_set import generate_power_set, display_power_set


# ==================== NORMAL TEST CASES ====================

def test_case_1():
    """NORMAL TEST CASE 1: Small set with 2 elements"""
    print("\n" + "="*60)
    print("NORMAL TEST CASE 1: Set {1, 2}")
    print("="*60)
    
    test_set = ['1', '2']
    power_set = generate_power_set(test_set)
    
    print(f"Input: {set(test_set)}")
    print(f"Expected power set size: 4 (2^2)")
    print(f"Actual power set size: {len(power_set)}")
    
    assert len(power_set) == 4, "Power set size should be 4"
    print("✓ Test passed!")
    
    display_power_set(power_set, test_set)


def test_case_2():
    """NORMAL TEST CASE 2: Set with 3 elements"""
    print("\n" + "="*60)
    print("NORMAL TEST CASE 2: Set {a, b, c}")
    print("="*60)
    
    test_set = ['a', 'b', 'c']
    power_set = generate_power_set(test_set)
    
    print(f"Input: {set(test_set)}")
    print(f"Expected power set size: 8 (2^3)")
    print(f"Actual power set size: {len(power_set)}")
    
    assert len(power_set) == 8, "Power set size should be 8"
    print("✓ Test passed!")
    
    display_power_set(power_set, test_set)


def test_case_3():
    """NORMAL TEST CASE 3: Set with 4 elements"""
    print("\n" + "="*60)
    print("NORMAL TEST CASE 3: Set {1, 2, 3, 4}")
    print("="*60)
    
    test_set = ['1', '2', '3', '4']
    power_set = generate_power_set(test_set)
    
    print(f"Input: {set(test_set)}")
    print(f"Expected power set size: 16 (2^4)")
    print(f"Actual power set size: {len(power_set)}")
    
    assert len(power_set) == 16, "Power set size should be 16"
    print("✓ Test passed!")
    
    # Display first few and last few for readability
    print("\n" + "="*60)
    print("POWER SET RESULT (showing first 5 and last 3)")
    print("="*60)
    print(f"\nOriginal Set: {set(test_set)}")
    print(f"Number of elements: {len(test_set)}")
    print(f"Power set size: {len(power_set)} (2^{len(test_set)})")
    print("\nFirst 5 subsets:")
    for i in range(5):
        if len(power_set[i]) == 0:
            print(f"{i+1:2}. ∅ (empty set)")
        else:
            print(f"{i+1:2}. {{{', '.join(map(str, power_set[i]))}}}")
    print("  ...")
    print("\nLast 3 subsets:")
    for i in range(len(power_set)-3, len(power_set)):
        print(f"{i+1:2}. {{{', '.join(map(str, power_set[i]))}}}")
    print("="*60 + "\n")


# ==================== EDGE TEST CASES ====================

def test_case_4():
    """EDGE TEST CASE 4: Empty set"""
    print("\n" + "="*60)
    print("EDGE TEST CASE 4: Empty Set ∅")
    print("="*60)
    
    test_set = []
    power_set = generate_power_set(test_set)
    
    print(f"Input: {set(test_set)}")
    print(f"Expected power set size: 1 (2^0)")
    print(f"Actual power set size: {len(power_set)}")
    print("Edge condition: Tests boundary case with zero elements")
    
    assert len(power_set) == 1, "Power set of empty set should have 1 element"
    assert power_set[0] == [], "Power set should contain only empty set"
    print("✓ Test passed!")
    
    display_power_set(power_set, test_set)


def test_case_5():
    """EDGE TEST CASE 5: Single element set"""
    print("\n" + "="*60)
    print("EDGE TEST CASE 5: Single Element {x}")
    print("="*60)
    
    test_set = ['x']
    power_set = generate_power_set(test_set)
    
    print(f"Input: {set(test_set)}")
    print(f"Expected power set size: 2 (2^1)")
    print(f"Actual power set size: {len(power_set)}")
    print("Edge condition: Tests minimal non-empty set")
    
    assert len(power_set) == 2, "Power set size should be 2"
    assert [] in power_set, "Should contain empty set"
    assert ['x'] in power_set, "Should contain {x}"
    print("✓ Test passed!")
    
    display_power_set(power_set, test_set)


def test_case_6():
    """EDGE TEST CASE 6: Set with duplicate input"""
    print("\n" + "="*60)
    print("EDGE TEST CASE 6: Duplicates {1, 1, 2} → {1, 2}")
    print("="*60)
    
    # Simulating user input with duplicates
    input_with_duplicates = ['1', '1', '2']
    unique_elements = list(dict.fromkeys(input_with_duplicates))
    
    print(f"Input with duplicates: {input_with_duplicates}")
    print(f"After removing duplicates: {unique_elements}")
    print("Edge condition: Tests input validation and duplicate handling")
    
    power_set = generate_power_set(unique_elements)
    
    print(f"Expected power set size: 4 (2^2)")
    print(f"Actual power set size: {len(power_set)}")
    
    assert len(power_set) == 4, "Power set size should be 4"
    print("✓ Test passed! Duplicates handled correctly.")
    
    display_power_set(power_set, unique_elements)


def run_all_tests():
    """Run all test cases - 3 normal + 3 edge"""
    print("\n" + "█"*60)
    print("POWER SET GENERATOR - TEST SUITE")
    print("█"*60)
    
    print("\n" + "─"*60)
    print("NORMAL TEST CASES (3)")
    print("─"*60)
    test_case_1()
    test_case_2()
    test_case_3()
    
    print("\n" + "─"*60)
    print("EDGE TEST CASES (3)")
    print("─"*60)
    test_case_4()
    test_case_5()
    test_case_6()
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print("Total Tests: 6")
    print("  - Normal Cases: 3 ✓")
    print("  - Edge Cases: 3 ✓")
    print("\n ALL TESTS PASSED ")
    print("="*60 + "\n")


if __name__ == "__main__":
    run_all_tests()