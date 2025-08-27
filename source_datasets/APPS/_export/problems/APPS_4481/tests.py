import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nbeat\nvet\nbeet\nbed\nvet\nbet\nbeet\n') == 'beet\nvet\n'
    assert solve('8\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\nbuffalo\n') == 'buffalo\n'
    assert solve('7\nbass\nbass\nkick\nkick\nbass\nkick\nkick\n') == 'kick\n'
    assert solve('4\nushi\ntapu\nnichia\nkun\n') == 'kun\nnichia\ntapu\nushi\n'
    print('OK')

if __name__ == '__main__':
    main()
