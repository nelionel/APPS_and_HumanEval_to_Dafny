import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100\n50\n50\n') == '50\n'
    assert solve('199\n60\n40\n') == '119.4\n'
    assert solve('1\n1\n1\n') == '0.5\n'
    assert solve('1\n1\n500\n') == '0.001996007984\n'
    assert solve('1\n500\n1\n') == '0.998003992\n'
    assert solve('1\n500\n500\n') == '0.5\n'
    assert solve('1000\n1\n1\n') == '500\n'
    assert solve('1000\n1\n500\n') == '1.996007984\n'
    assert solve('1000\n500\n1\n') == '998.003992\n'
    assert solve('1000\n500\n500\n') == '500\n'
    assert solve('101\n11\n22\n') == '33.66666667\n'
    assert solve('987\n1\n3\n') == '246.75\n'
    assert solve('258\n25\n431\n') == '14.14473684\n'
    assert solve('979\n39\n60\n') == '385.6666667\n'
    assert solve('538\n479\n416\n') == '287.9351955\n'
    assert solve('583\n112\n248\n') == '181.3777778\n'
    assert solve('978\n467\n371\n') == '545.0190931\n'
    assert solve('980\n322\n193\n') == '612.7378641\n'
    assert solve('871\n401\n17\n') == '835.576555\n'
    assert solve('349\n478\n378\n') == '194.885514\n'
    print('OK')

if __name__ == '__main__':
    main()
