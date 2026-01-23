
def problem_set(problems, problem_number: str, label: str, desc: str):
    if (not problem_number):
        problem_number = ''

    print(f'Problem {problem_number} ({label}): {desc}')
    for i in range(len(problems)):
        print(f'### Problem {problem_number}' + chr(97+i) + ' ###')
        problems[i]()
        print()