def analyze_password(
        password,
        min_length=8,
        require_digit=True,
):

        total_rules = 0
        missing_rules  = []
        rules_passed = 0

        # délka hesla
        total_rules += 1
        if len(password) >= min_length:
            rules_passed += 1
        else:
            missing_rules.append("min_length")

        # číslice
        if require_digit:
            total_rules += 1
            if any(char.isdigit() for char in password):
                rules_passed += 1
        else:
            missing_rules.append("digit")

        score_percent = (rules_passed / total_rules) * 100
        is_strong = rules_passed == total_rules
        return missing_rules, score_percent, is_strong

print(analyze_password("adl456"))
