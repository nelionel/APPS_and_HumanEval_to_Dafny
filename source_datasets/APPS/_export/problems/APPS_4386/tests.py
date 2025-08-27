import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3200\npink\n') == 'pink\n'
    assert solve('3199\npink\n') == 'red\n'
    assert solve('4049\nred\n') == 'red\n'
    assert solve('2800\na\n') == 'red\n'
    assert solve('4999\nzzzzzzzzzz\n') == 'zzzzzzzzzz\n'
    assert solve('2999\nwhite\n') == 'red\n'
    assert solve('3201\npurple\n') == 'purple\n'
    assert solve('3198\nred\n') == 'red\n'
    assert solve('4998\nrainbow\n') == 'rainbow\n'
    print('OK')

if __name__ == '__main__':
    main()
