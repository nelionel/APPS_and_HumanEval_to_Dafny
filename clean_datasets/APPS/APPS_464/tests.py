import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 6\n......\n..*...\n.****.\n..*...\n..*...\n') == 'YES\n'
    assert solve('3 5\n..*..\n****.\n.*...\n') == 'NO\n'
    assert solve('7 7\n.......\n...*...\n..****.\n...*...\n...*...\n.......\n.*.....\n') == 'NO\n'
    assert solve('5 6\n..**..\n..**..\n******\n..**..\n..**..\n') == 'NO\n'
    assert solve('3 7\n.*...*.\n***.***\n.*...*.\n') == 'NO\n'
    assert solve('5 10\n..........\n..*.......\n.*.******.\n..*.......\n..........\n') == 'NO\n'
    assert solve('1 1\n*\n') == 'NO\n'
    assert solve('3 3\n*.*\n***\n*.*\n') == 'NO\n'
    assert solve('10 10\n..........\n..........\n....*.....\n....*.....\n.*******..\n....*.....\n....*.....\n..........\n....*.....\n..........\n') == 'NO\n'
    assert solve('5 5\n..*..\n.....\n..*..\n.***.\n..*..\n') == 'NO\n'
    assert solve('7 4\n.*..\n***.\n.*..\n....\n.*..\n***.\n.*..\n') == 'NO\n'
    assert solve('3 3\n...\n...\n...\n') == 'NO\n'
    assert solve('10 10\n..........\n..........\n....*.....\n....*.....\n.*******..\n....*.....\n....*.....\n..........\n....**....\n..........\n') == 'NO\n'
    assert solve('5 5\n.....\n.....\n.....\n.....\n.....\n') == 'NO\n'
    assert solve('3 3\n...\n..*\n.**\n') == 'NO\n'
    assert solve('2 2\n..\n..\n') == 'NO\n'
    assert solve('5 5\n.*...\n***..\n.*.*.\n..***\n...*.\n') == 'NO\n'
    assert solve('7 3\n.*.\n***\n.*.\n...\n.*.\n***\n.*.\n') == 'NO\n'
    assert solve('5 5\n..*..\n.***.\n..*..\n.....\n..*..\n') == 'NO\n'
    assert solve('5 7\n...*...\n.......\n...*...\n..***..\n...*...\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
