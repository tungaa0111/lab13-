# AI1 – ChatGPT (GPT-6)

## Ашигласан AI
ChatGPT – GPT-6

## Prompt

You are a Python testing assistant. Analyze the provided calc.py module and
its docstring specification.

Generate a pytest test suite for calc.py.

Requirements:
1. Test letter_grade boundaries and invalid inputs.
2. Test gpa normal and empty inputs.
3. Test scholarship eligibility conditions and invalid inputs.
4. Test total_score valid inputs and each input boundary.
5. Include a test that checks lab > 40 raises ValueError, using valid
   values for all other arguments.
6. Do not modify calc.py.
7. Use pytest.
8. If a test exposes a real implementation bug, mark only that test with
   pytest.mark.xfail(strict=True) and explain why.
9. Do not assume behavior that is not stated in the docstring.
10. Keep the tests readable and beginner-friendly.

Generate the complete test file.
