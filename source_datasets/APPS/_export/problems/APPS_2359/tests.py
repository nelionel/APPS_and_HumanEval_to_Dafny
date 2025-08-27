import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n30 10 20\n41 15 30\n18 13 18\n') == '2\n7\n1\n'
    assert solve('1\n114515 114514 114514\n') == '2\n'
    assert solve('1\n999855 999262 999557\n') == '2\n'
    assert solve('1\n1138 4 643\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
