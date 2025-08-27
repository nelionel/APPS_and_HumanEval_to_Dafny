import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2\n3\n5\n') == '3\n1\n7\n'
    assert solve('9\n15\n7\n12\n122\n127\n99\n1999999\n255\n8388607\n') == '5\n1\n15\n127\n1\n127\n2097151\n85\n178481\n'
    assert solve('1\n228\n') == '255\n'
    print('OK')

if __name__ == '__main__':
    main()
