import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4\nRLRL\n6\nLRRRRL\n8\nRLLRRRLL\n12\nLLLLRRLRRRLL\n5\nRRRRR\n') == '0\n1\n1\n3\n2\n'
    assert solve('1\n27\nLLLLRRLRLRRRRLRLLLLLLLLLLLL\n') == '6\n'
    assert solve('1\n31\nLLLLRRLRLRRRRLRLLLLLLRRRRLLLLLL\n') == '7\n'
    assert solve('1\n27\nLLLLRRLRRLRLLLLLLRRRRLLLLLL\n') == '6\n'
    assert solve('1\n28\nLLLLLLLLLLLLLLLRRRRLRRLLRLRL\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
