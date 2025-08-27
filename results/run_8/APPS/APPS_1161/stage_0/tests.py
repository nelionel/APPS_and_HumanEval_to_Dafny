import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('[<}){}\n') == '2\n'
    assert solve('{()}[]\n') == '0\n'
    assert solve(']]\n') == 'Impossible\n'
    assert solve('>\n') == 'Impossible\n'
    assert solve('{}\n') == '0\n'
    assert solve('{}\n') == '0\n'
    assert solve('{]\n') == '1\n'
    assert solve('{]\n') == '1\n'
    assert solve('{]\n') == '1\n'
    assert solve('[]{[]({)([\n') == 'Impossible\n'
    assert solve('(([{>}{[{[)]]>>]\n') == '7\n'
    assert solve('((<>)[]<]><]\n') == '3\n'
    assert solve('[[([[(>]>)))[<)>\n') == '6\n'
    assert solve('({)[}<)](}\n') == '5\n'
    assert solve('(}{)[<][)(]}\n') == '6\n'
    assert solve('>}({>]{[}<{<{{)[]]{)]>]]]<(][{)<<<{<<)>)()[>{<]]{}<>}}}}(>}<})(][>{((<{<)]}>)))][>[}[])<]){]]][<[)([\n') == 'Impossible\n'
    assert solve('<<[<{{<([({<<[)<>(]]){})>[](])[)))[[}>]<)>[[>{>>>[<]}<>>)[>]<{)<[><(<]][>(>]>][(<][{]}(()<[()[>><<])<]})]<]}{)\n') == '45\n'
    assert solve('[<<{{((}[}<<)<)>})(][{>}})((>)<[)[>}[})[)>()[()[((}<<(>)<>](<>(}[>})[[[{)<}<<(}{>>}[<([[])<><)]<{>}[>>>{({>)}]})>)\n') == '42\n'
    assert solve('(<[([(<({>(}{]>[(})])}])()<<}{]{[>]>(>>[(>>}[){(}<[{(()]{{<(<{][[{<><{<{)<>>]}}}{)(}{})}[<))>>}((({>){({}{{]}]>>}})>))\n') == '43\n'
    assert solve('{(]}<([]<]{>]<{<({{{<>))}[({(}{)[}({>]}}<<)}<]))(<>(>{>{{{)<}({<]<>{)(>[)>{({}<([<[[)]><>{]}}(>]{}<)[})]}]]}]}>}\n') == '40\n'
    print('OK')

if __name__ == '__main__':
    main()
