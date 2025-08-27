import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('48\n') == '9 42\n'
    assert solve('6\n') == '6 6\n'
    assert solve('1\n') == '1 1\n'
    assert solve('994\n') == '12 941\n'
    assert solve('567000123\n') == '16 566998782\n'
    assert solve('123830583943\n') == '17 123830561521\n'
    assert solve('3842529393411\n') == '17 3842529383076\n'
    assert solve('999999993700000\n') == '18 999999993541753\n'
    assert solve('2\n') == '2 2\n'
    assert solve('7\n') == '7 7\n'
    assert solve('8\n') == '7 7\n'
    assert solve('9\n') == '7 7\n'
    assert solve('112\n') == '10 106\n'
    assert solve('113\n') == '10 113\n'
    assert solve('114\n') == '11 114\n'
    assert solve('265\n') == '11 212\n'
    assert solve('995\n') == '12 995\n'
    assert solve('200385\n') == '14 200355\n'
    assert solve('909383000\n') == '16 909381874\n'
    assert solve('108000000057\n') == '17 107986074062\n'
    print('OK')

if __name__ == '__main__':
    main()
