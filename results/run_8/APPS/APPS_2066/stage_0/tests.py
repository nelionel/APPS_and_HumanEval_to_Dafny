import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nabcd\ngg\ncodeforces\nabaca\n') == 'bdac\ngg\ndfrcceeoos\nNo answer\n'
    assert solve('1\nddb\n') == 'bdd\n'
    assert solve('1\nheaghhcgfb\n') == 'bfhhhacegg\n'
    assert solve('1\neefbhgeabache\n') == 'bbfhhaaceeeeg\n'
    assert solve('1\ndgeegbeabh\n') == 'bbdhaeeegg\n'
    assert solve('1\nzcbacx\n') == 'bxzacc\n'
    assert solve('1\nxyxzz\n') == 'No answer\n'
    assert solve('1\nzyy\n') == 'No answer\n'
    print('OK')

if __name__ == '__main__':
    main()
