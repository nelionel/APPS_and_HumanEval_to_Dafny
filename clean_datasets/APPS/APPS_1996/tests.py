import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n! abc\n. ad\n. b\n! cd\n? c\n') == '1\n'
    assert solve('8\n! hello\n! codeforces\n? c\n. o\n? d\n? h\n. l\n? e\n') == '2\n'
    assert solve('7\n! ababahalamaha\n? a\n? b\n? a\n? b\n? a\n? h\n') == '0\n'
    assert solve('4\n! abcd\n! cdef\n? d\n? c\n') == '0\n'
    assert solve('1\n? q\n') == '0\n'
    assert solve('15\n. r\n? e\n. s\n. rw\n? y\n. fj\n. zftyd\n? r\n! wq\n? w\n? p\n. ours\n. dto\n. lbyfru\n? q\n') == '2\n'
    assert solve('3\n. abcdefghijklmnopqrstuvwxy\n? a\n? z\n') == '1\n'
    assert solve('3\n. abcdefghijklmnopqrstuvwxy\n! z\n? z\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
