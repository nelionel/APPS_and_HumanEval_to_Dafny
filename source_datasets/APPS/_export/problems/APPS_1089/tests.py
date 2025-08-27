import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2\n') == '8\n'
    assert solve('4 5 4\n') == '87210\n'
    assert solve('100 100 5000\n') == '817260251\n'
    assert solve('14 69 555\n') == '231768942\n'
    assert solve('43 51 1433\n') == '309735584\n'
    assert solve('65 22 1185\n') == '806248759\n'
    assert solve('26 27 688\n') == '720045675\n'
    assert solve('62 92 1099\n') == '110572554\n'
    assert solve('40 950 33442\n') == '392985976\n'
    assert solve('17 2325 38962\n') == '29564657\n'
    assert solve('155776 1 112696\n') == '837491985\n'
    assert solve('48 705 31323\n') == '986527212\n'
    assert solve('39 3511 128602\n') == '21106141\n'
    assert solve('50 1039 16956\n') == '368877029\n'
    assert solve('4490 37 10880\n') == '388659457\n'
    assert solve('491 405 148903\n') == '206234613\n'
    assert solve('472 402 65379\n') == '776614141\n'
    assert solve('483 411 39319\n') == '729562867\n'
    assert solve('435 448 126173\n') == '779238467\n'
    assert solve('454 424 168618\n') == '804548732\n'
    print('OK')

if __name__ == '__main__':
    main()
