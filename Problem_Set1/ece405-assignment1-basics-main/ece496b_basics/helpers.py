
def iter_problems(problems, problem_number):
    if (not problem_number):
        problem_number = ''

    print()
    for i in range(len(problems)):
        print(f'### Problem {problem_number}' + chr(97+i) + ' ###')
        problems[i]()
        print()