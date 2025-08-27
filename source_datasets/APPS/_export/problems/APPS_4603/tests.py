import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('600\n300\n220\n420\n') == '520\n'
    assert solve('555\n555\n400\n200\n') == '755\n'
    assert solve('549\n817\n715\n603\n') == '1152\n'
    print('OK')

if __name__ == '__main__':
    main()
