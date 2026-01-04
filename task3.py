def check_brackets(expression):
    stack = []
    # Словник відповідності: закриваюча дужка -> відкриваюча
    matching_brackets = {')': '(', ']': '[', '}': '{'}
    opening_brackets = set(matching_brackets.values())
    
    for char in expression:
        # Якщо це відкриваюча дужка - кладемо в стек
        if char in opening_brackets:
            stack.append(char)
        
        # Якщо це закриваюча дужка
        elif char in matching_brackets:
            # Перевіряємо, чи стек не пустий
            if not stack:
                return "Несиметрично" # Є закриваюча, але немає відкриваючої
            
            # Дістаємо останню відкриту дужку зі стека
            last_open = stack.pop()
            
            # Перевіряємо, чи відповідає вона поточній закриваючій
            if last_open != matching_brackets[char]:
                return "Несиметрично" # Дужки різного типу (напр. ( і ])

    # Після проходження всього рядка стек має бути пустим
    if not stack:
        return "Симетрично"
    else:
        return "Несиметрично" # Залишились незакриті дужки

# Тестування
examples = [
    "( ){[ 1 ]( 1 + 3 )( ){ }}:",
    "( 23 ( 2 - 3);",
    "( 11 }",
    "((()))",
    "([{}])",
    "([)]" # Несиметрично (перетин)
]

for ex in examples:
    # Видаляємо зайві пробіли для красивого виводу
    clean_ex = ex.strip()
    result = check_brackets(clean_ex)
    print(f"{clean_ex}: {result}")