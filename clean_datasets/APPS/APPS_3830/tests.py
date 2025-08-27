import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4\n-><-\n5\n>>>>>\n3\n<--\n2\n<>\n') == '3\n5\n3\n0\n'
    assert solve('36\n2\n--\n2\n>-\n2\n<-\n2\n->\n2\n>>\n2\n<>\n2\n-<\n2\n><\n2\n<<\n3\n---\n3\n>--\n3\n<--\n3\n->-\n3\n>>-\n3\n<>-\n3\n-<-\n3\n><-\n3\n<<-\n3\n-->\n3\n>->\n3\n<->\n3\n->>\n3\n>>>\n3\n<>>\n3\n-<>\n3\n><>\n3\n<<>\n3\n--<\n3\n>-<\n3\n<-<\n3\n-><\n3\n>><\n3\n<><\n3\n-<<\n3\n><<\n3\n<<<\n') == '2\n2\n2\n2\n2\n0\n2\n0\n2\n3\n3\n3\n3\n3\n2\n3\n2\n3\n3\n3\n2\n3\n3\n0\n2\n0\n0\n3\n2\n3\n2\n0\n0\n3\n0\n3\n'
    assert solve('1\n6\n<<->>-\n') == '4\n'
    assert solve('1\n5\n>>-<-\n') == '4\n'
    assert solve('1\n7\n-<<->>-\n') == '5\n'
    assert solve('1\n5\n>-<<-\n') == '4\n'
    assert solve('4\n5\n->>-<\n4\n-><-\n5\n>>>>>\n3\n<--\n') == '4\n3\n5\n3\n'
    assert solve('1\n7\n->>-<<-\n') == '5\n'
    assert solve('1\n12\n->>>>--<<<<-\n') == '6\n'
    assert solve('1\n6\n->-<<-\n') == '5\n'
    assert solve('1\n5\n<->>-\n') == '4\n'
    assert solve('1\n15\n--->>>---<<<---\n') == '11\n'
    assert solve('1\n15\n-->>>>---<<<---\n') == '10\n'
    assert solve('1\n6\n->>-<-\n') == '5\n'
    assert solve('1\n6\n>>>-<-\n') == '4\n'
    assert solve('6\n5\n>-<<-\n5\n<->-<\n6\n>>-<<-\n6\n>-<<->\n7\n>>-<-<-\n7\n>>-<->-\n') == '4\n4\n4\n4\n6\n6\n'
    assert solve('1\n7\n-->>-<-\n') == '6\n'
    assert solve('1\n7\n-->>--<\n') == '6\n'
    assert solve('1\n8\n--<<-->>\n') == '6\n'
    assert solve('1\n8\n<<-->>--\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
