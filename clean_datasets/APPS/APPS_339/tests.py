import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n2\n3\n1\n') == '6\n'
    assert solve('5\n5\n2\n20\n') == '8\n'
    assert solve('19\n3\n4\n2\n') == '12\n'
    assert solve('1845999546\n999435865\n1234234\n2323423\n') == '1044857680578777\n'
    assert solve('1604353664\n1604353665\n9993432\n1\n') == '16032999235141416\n'
    assert solve('777888456\n1\n98\n43\n') == '76233068590\n'
    assert solve('1162261467\n3\n1\n2000000000\n') == '1162261466\n'
    assert solve('1000000000\n1999999999\n789987\n184569875\n') == '789986999210013\n'
    assert solve('2000000000\n2\n1\n2000000000\n') == '1999999999\n'
    assert solve('1999888325\n3\n2\n2000000000\n') == '3333258884\n'
    assert solve('1897546487\n687\n89798979\n879876541\n') == '110398404423\n'
    assert solve('20\n1\n20\n1\n') == '380\n'
    assert solve('16\n5\n17\n3\n') == '54\n'
    assert solve('19\n19\n19\n1\n') == '1\n'
    assert solve('18\n2\n3\n16\n') == '40\n'
    assert solve('1\n11\n8\n9\n') == '0\n'
    assert solve('9\n10\n1\n20\n') == '8\n'
    assert solve('19\n10\n19\n2\n') == '173\n'
    assert solve('16\n9\n14\n2\n') == '100\n'
    assert solve('15\n2\n5\n2\n') == '21\n'
    print('OK')

if __name__ == '__main__':
    main()
