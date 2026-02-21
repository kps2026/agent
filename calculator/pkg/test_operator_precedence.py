# Test to verify operator precedence is working correctly
# 3 + 7 * 2 should equal 17 (not 20) because:
# Multiplication has higher precedence: 7 * 2 = 14
# Then addition: 3 + 14 = 17

from pkg.calculator import Calculator

calculator = Calculator()
result = calculator.evaluate("3 + 7 * 2")
print(f"3 + 7 * 2 = {result}")

if result == 17:
    print("✓ Correct! Operator precedence is working properly.")
elif result == 20:
    print("✗ Bug! Expression was evaluated left-to-right without precedence.")
else:
    print(f"✗ Unexpected result: {result}")
