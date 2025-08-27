import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n0\n') == 'cslnb\n'
    assert solve('2\n1 0\n') == 'cslnb\n'
    assert solve('2\n2 2\n') == 'sjfnb\n'
    assert solve('3\n2 3 1\n') == 'sjfnb\n'
    assert solve('3\n3 3 3\n') == 'cslnb\n'
    assert solve('3\n4 4 4\n') == 'cslnb\n'
    assert solve('4\n2 2 4 4\n') == 'cslnb\n'
    assert solve('5\n2 2 4 4 7\n') == 'cslnb\n'
    assert solve('7\n7 7 7 1 0 2 3\n') == 'cslnb\n'
    assert solve('7\n7 7 7 1 0 2 4\n') == 'cslnb\n'
    assert solve('14\n9 9 1000 2000 39999 48888 16 32 123456 959658 111 987584 125632 125468\n') == 'sjfnb\n'
    assert solve('14\n9 9 1000 2000 39999 48888 16 32 123456 959658 111 987584 125632 125477\n') == 'cslnb\n'
    assert solve('14\n6 66 89 84 89 66 123456 98745 3685 21457 15987 36528 14578 98658\n') == 'cslnb\n'
    assert solve('14\n6 66 89 84 89 66 123456 98745 3685 21457 15987 36528 14578 98633\n') == 'cslnb\n'
    assert solve('9\n8004 5687 1235 8004 5687 1235 999 789555 1222230\n') == 'cslnb\n'
    assert solve('9\n8004 5687 1235 8004 5687 1235 999 789555 1222235\n') == 'cslnb\n'
    assert solve('3\n0 0 5\n') == 'cslnb\n'
    assert solve('3\n0 0 6\n') == 'cslnb\n'
    assert solve('3\n3 4 4\n') == 'cslnb\n'
    assert solve('3\n4 5 5\n') == 'cslnb\n'
    print('OK')

if __name__ == '__main__':
    main()
