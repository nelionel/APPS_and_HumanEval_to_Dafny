import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nDDRRR\n') == 'D\n'
    assert solve('6\nDDRRRR\n') == 'R\n'
    assert solve('1\nD\n') == 'D\n'
    assert solve('1\nR\n') == 'R\n'
    assert solve('2\nDR\n') == 'D\n'
    assert solve('3\nRDD\n') == 'D\n'
    assert solve('3\nDRD\n') == 'D\n'
    assert solve('4\nDRRD\n') == 'D\n'
    assert solve('4\nDRRR\n') == 'R\n'
    assert solve('4\nRDRD\n') == 'R\n'
    assert solve('5\nDRDRR\n') == 'D\n'
    assert solve('4\nRRRR\n') == 'R\n'
    assert solve('5\nRDDRD\n') == 'D\n'
    assert solve('5\nDDRRD\n') == 'D\n'
    assert solve('5\nDRRRD\n') == 'R\n'
    assert solve('5\nDDDDD\n') == 'D\n'
    assert solve('6\nDRRDDR\n') == 'D\n'
    assert solve('7\nRDRDRDD\n') == 'R\n'
    assert solve('7\nRDRDDRD\n') == 'D\n'
    assert solve('7\nRRRDDDD\n') == 'R\n'
    print('OK')

if __name__ == '__main__':
    main()
