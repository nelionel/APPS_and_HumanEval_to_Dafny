import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n2\nVladik netman\n2\n?: Hello, Vladik!\n?: Hi\n') == 'netman: Hello, Vladik!\nVladik: Hi\n'
    assert solve('1\n2\nnetman vladik\n3\nnetman:how are you?\n?:wrong message\nvladik:im fine\n') == 'Impossible\n'
    assert solve('2\n3\nnetman vladik Fedosik\n2\n?: users are netman, vladik, Fedosik\nvladik: something wrong with this chat\n4\nnetman tigerrrrr banany2001 klinchuh\n4\n?: tigerrrrr, banany2001, klinchuh, my favourite team ever, are you ready?\nklinchuh: yes, coach!\n?: yes, netman\nbanany2001: yes of course.\n') == 'Impossible\nnetman: tigerrrrr, banany2001, klinchuh, my favourite team ever, are you ready?\nklinchuh: yes, coach!\ntigerrrrr: yes, netman\nbanany2001: yes of course.\n'
    assert solve('1\n1\nb\n1\nb:lala!\n') == 'b:lala!\n'
    assert solve('1\n1\nb\n1\n?:lala b!\n') == 'Impossible\n'
    assert solve('1\n1\nb\n2\n?:lala hhe!\nb:wat?\n') == 'Impossible\n'
    assert solve('1\n3\nA B C\n3\nA: HI\n?: HI\nB: HI\n') == 'A: HI\nC: HI\nB: HI\n'
    print('OK')

if __name__ == '__main__':
    main()
