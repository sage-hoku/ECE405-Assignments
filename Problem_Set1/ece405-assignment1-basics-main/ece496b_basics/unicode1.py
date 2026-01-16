import helpers

# chr(0) returns an invisible character which is not a space, NoneType, or empty.
def problem_a():
    print('a' + chr(0) + 'b')
    print(type(chr(0)))
    print(chr(0) == '')
    print(chr(0) == None)

# Although chr(0) is represented by a single hex value like other characters ('\x00'), it does not visibly appear when printed.
def problem_b():
    print(chr(0).__repr__())
    print(chr(1).__repr__())

# When chr(0) occurs in a string, it is omitted, but when represented on its own (in the console), it appears as the hex value '\x00'.
def problem_c():
    print('chr(0): ' + '\''+ chr(0) + '\'')
    print("this is a test" + chr(0) + "string")

def __main__():
    helpers.iter_problems([problem_a, problem_b, problem_c], problem_number='1')

__main__()