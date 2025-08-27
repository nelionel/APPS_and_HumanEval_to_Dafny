import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 4 5\n(())()()\nRDLD\n') == '()\n'
    assert solve('12 5 3\n((()())(()))\nRRDLD\n') == '(()(()))\n'
    assert solve('8 8 8\n(())()()\nLLLLLLDD\n') == '()()\n'
    assert solve('4 2 2\n()()\nLD\n') == '()\n'
    assert solve('6 4 1\n()()()\nDRRD\n') == '()\n'
    assert solve('8 2 4\n(())()()\nRR\n') == '(())()()\n'
    assert solve('10 7 3\n(()())()()\nRDLRDRD\n') == '()\n'
    assert solve('12 10 11\n(())()()()()\nDLRDLRDDLR\n') == '(())\n'
    assert solve('14 8 13\n((())())((()))\nDLRLLRLR\n') == '((())())()\n'
    assert solve('16 2 10\n(((())())())()()\nLD\n') == '(())()()\n'
    assert solve('18 8 11\n((()))(()()()())()\nLLLRRRRD\n') == '((()))(()()())()\n'
    assert solve('20 16 3\n(()()())()(())()()()\nLDRRRRRRLRLRLLLL\n') == '(()())()(())()()()\n'
    assert solve('22 9 12\n(()())((()()())())()()\nRDLLLRDRL\n') == '(()())((())())()()\n'
    assert solve('24 15 14\n((()())()()())(())()()()\nLDRRLDLDRRDDLRL\n') == '()\n'
    assert solve('26 3 15\n((())())(((())()()))(())()\nRDL\n') == '((())())(((())()))(())()\n'
    assert solve('28 13 16\n(()()())(()()())(())(())()()\nLRLDRRRRRLLLR\n') == '(()()())(()())(())(())()()\n'
    assert solve('30 18 15\n(()((()()())()(())())())()()()\nRRRLRRRLRRDLLLDRDR\n') == '()()\n'
    assert solve('32 6 19\n((()())((())())())((())()(()))()\nLDRLRR\n') == '((())()(()))()\n'
    assert solve('34 8 20\n(())((()())()((())())()()())()()()\nRLLDLRRL\n') == '(())((()())()((()))()()())()()()\n'
    assert solve('36 11 36\n(()()()()())((())())(()()())((())())\nLDLRLLLLRLR\n') == '(()()()()())((())())(()()())((()))\n'
    print('OK')

if __name__ == '__main__':
    main()
