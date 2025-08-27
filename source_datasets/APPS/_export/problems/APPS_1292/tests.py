import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2\n1 1\n1..\n...\n..2\n') == '6 3 \n'
    assert solve('3 4 4\n1 1 1 1\n....\n#...\n1234\n') == '1 4 3 3 \n'
    assert solve('3 4 2\n1 1\n....\n1..2\n....\n') == '6 6 \n'
    assert solve('3 4 2\n2 1\n....\n1..2\n....\n') == '9 3 \n'
    assert solve('4 4 2\n1 1000000000\n....\n....\n..2.\n...1\n') == '3 13 \n'
    assert solve('4 4 2\n1 1000000000\n....\n....\n..1.\n...2\n') == '15 1 \n'
    assert solve('1 1 1\n1\n1\n') == '1 \n'
    assert solve('5 5 1\n1\n.....\n.....\n..1..\n.....\n.....\n') == '25 \n'
    assert solve('4 7 2\n13 1\n....###\n.#..1..\n.#.###.\n2#.....\n') == '18 1 \n'
    assert solve('3 8 3\n1 1 1\n.222.321\n2.##3.31\n2#1.2131\n') == '7 10 4 \n'
    assert solve('4 7 2\n13 1\n###....\n..1..#.\n.###.#.\n.....#2\n') == '18 1 \n'
    assert solve('4 4 2\n5 1\n1#.2\n.#..\n####\n....\n') == '2 4 \n'
    assert solve('4 4 2\n5 1\n1#.2\n.#..\n.##.\n....\n') == '8 4 \n'
    assert solve('5 5 1\n1\n#####\n#####\n#####\n###1#\n#####\n') == '1 \n'
    assert solve('5 5 1\n100\n..#..\n..#..\n###..\n...1.\n.....\n') == '16 \n'
    assert solve('3 7 1\n1\n###11..\n1...11.\n.1#1##.\n') == '15 \n'
    assert solve('4 4 2\n3 1\n1#.2\n.#..\n.#..\n....\n') == '8 5 \n'
    assert solve('2 2 2\n1 1\n.1\n2.\n') == '3 1 \n'
    assert solve('2 3 2\n1 2\n...\n21.\n') == '4 2 \n'
    assert solve('3 3 2\n4 1\n1#2\n.#.\n...\n') == '5 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
