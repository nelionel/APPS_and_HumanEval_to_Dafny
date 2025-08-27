import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 10\n17:05:53\n17:05:58\n17:06:01\n22:39:47\n') == '3\n1\n2\n2\n3\n'
    assert solve('1 2 86400\n00:00:00\n') == 'No solution\n'
    assert solve('5 2 40000\n06:30:57\n07:27:25\n09:10:21\n11:05:03\n12:42:37\n') == '2\n1\n2\n2\n2\n2\n'
    assert solve('7 4 30000\n05:08:54\n05:35:53\n06:03:20\n06:17:50\n09:29:46\n11:35:29\n14:49:02\n') == '5\n1\n2\n3\n4\n4\n4\n5\n'
    assert solve('10 3 30000\n00:06:54\n00:42:06\n03:49:45\n04:38:35\n05:33:30\n05:51:46\n10:46:34\n14:34:59\n14:40:06\n14:53:13\n') == '6\n1\n2\n3\n3\n3\n3\n4\n5\n6\n6\n'
    assert solve('1 1 86400\n00:00:00\n') == '1\n1\n'
    assert solve('2 2 10\n17:05:53\n17:05:58\n') == '2\n1\n2\n'
    print('OK')

if __name__ == '__main__':
    main()
