import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 4 3 2\n') == '4\nLRRR\n'
    assert solve('7\n1 3 5 6 5 4 2\n') == '6\nLRLRRR\n'
    assert solve('3\n2 2 2\n') == '1\nR\n'
    assert solve('4\n1 2 4 3\n') == '4\nLLRR\n'
    assert solve('15\n37504 79054 80071 95721 135743 164345 189260 190810 191657 196168 200000 200000 190810 190018 185437\n') == '13\nLLLLLLRLRLLLL\n'
    assert solve('4\n1 2 3 4\n') == '4\nLLLR\n'
    assert solve('6\n1 2 3 4 2 3\n') == '4\nLLLL\n'
    assert solve('4\n2 2 2 3\n') == '2\nLR\n'
    assert solve('4\n1 3 2 2\n') == '3\nLRL\n'
    assert solve('12\n2 3 5 2 5 8 9 4 6 5 2 2\n') == '3\nLLL\n'
    assert solve('10\n1 2 1 5 6 1 1 2 7 1\n') == '2\nRR\n'
    assert solve('5\n1 2 1 3 1\n') == '2\nRR\n'
    assert solve('4\n4 2 2 2\n') == '2\nRL\n'
    assert solve('17\n1 1 3 1 2 3 1 1 1 2 2 2 3 2 1 3 3\n') == '2\nLR\n'
    assert solve('5\n5 4 4 2 1\n') == '4\nRRRL\n'
    assert solve('10\n5 10 2 1 4 9 9 5 5 5\n') == '2\nLL\n'
    assert solve('2\n1 1\n') == '1\nR\n'
    assert solve('4\n3 3 3 4\n') == '2\nLR\n'
    assert solve('17\n1 2 2 1 1 1 2 1 2 2 3 1 3 2 3 1 1\n') == '2\nLL\n'
    assert solve('45\n1 3 4 6 8 5 1 5 10 10 8 3 2 7 4 1 9 8 9 1 9 10 10 4 7 8 7 7 7 10 8 8 3 8 1 9 8 5 9 3 6 10 3 1 3\n') == '5\nLLLLL\n'
    print('OK')

if __name__ == '__main__':
    main()
