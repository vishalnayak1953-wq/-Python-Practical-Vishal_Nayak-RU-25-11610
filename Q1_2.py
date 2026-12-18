# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

import re


def mask_sensitive_text(text):
    """Mask email addresses and phone-like digit sequences in the paragraph."""
    text = re.sub(
        r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})',
        r'\1***\2', text
    )

    def mask_phone(match):
        digits = re.sub(r'\D', '', match.group())
        if len(digits) < 7:
            return match.group()
        return '*' * (len(digits) - 4) + digits[-4:]

    return re.sub(r'(?<!\w)(?:\+?\d[\d\s().-]{6,}\d)(?!\w)', mask_phone, text)


def analyze_password(password):
    """Return each password rule and the total strength score out of five."""
    rules = {
        'At least 10 characters': len(password) >= 10,
        'Contains uppercase and lowercase letters': (
            any(ch.isupper() for ch in password)
            and any(ch.islower() for ch in password)
        ),
        'Contains at least one digit': any(ch.isdigit() for ch in password),
        'Contains at least one symbol': any(not ch.isalnum() and not ch.isspace() for ch in password),
        'Contains no spaces': not any(ch.isspace() for ch in password),
    }
    return rules, sum(rules.values())


def main():
    print('=== TEXT FORENSICS & PASSWORD POLICY AUDITOR ===')
    paragraph = input('Enter a multi-word paragraph: ').strip()
    password = input('Enter a candidate password: ')

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [part for part in re.split(r'[.!?]+', paragraph) if part.strip()]
    upper = sum(ch.isupper() for ch in paragraph)
    lower = sum(ch.islower() for ch in paragraph)
    digits = sum(ch.isdigit() for ch in paragraph)
    spaces = sum(ch.isspace() for ch in paragraph)
    special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

    normalized_words = [re.sub(r'[^A-Za-z0-9]', '', word).lower() for word in words]
    palindrome_words = [word for word in normalized_words if len(word) > 1 and word == word[::-1]]
    reversed_words = [word[::-1] for word in words]

    print('\n--- Paragraph Report ---')
    print(f'Word count: {len(words)}')
    print(f'Sentence count: {len(sentences)}')
    print(f'Uppercase characters: {upper}')
    print(f'Lowercase characters: {lower}')
    print(f'Digits: {digits}')
    print(f'Special symbols: {special}')
    print(f'Spaces: {spaces}')
    print('Palindrome words:', ', '.join(palindrome_words) if palindrome_words else 'None')
    print('Reversed words:', ' '.join(reversed_words) if reversed_words else 'None')
    print('Masked preview:', mask_sensitive_text(paragraph))

    rules, score = analyze_password(password)
    print('\n--- Password Security Report ---')
    for rule, passed in rules.items():
        status = 'PASS' if passed else 'FAIL'
        print(f'[{status}] {rule}')
    print(f'Password strength: {score}/5')


if __name__ == '__main__':
    main()
