import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('monday\ntuesday\n') == 'NO\n'
    assert solve('sunday\nsunday\n') == 'YES\n'
    assert solve('saturday\ntuesday\n') == 'YES\n'
    assert solve('tuesday\nthursday\n') == 'YES\n'
    assert solve('friday\nwednesday\n') == 'NO\n'
    assert solve('sunday\nsaturday\n') == 'NO\n'
    assert solve('monday\nmonday\n') == 'YES\n'
    assert solve('monday\nwednesday\n') == 'YES\n'
    assert solve('monday\nthursday\n') == 'YES\n'
    assert solve('monday\nfriday\n') == 'NO\n'
    assert solve('monday\nsaturday\n') == 'NO\n'
    assert solve('monday\nsunday\n') == 'NO\n'
    assert solve('tuesday\nmonday\n') == 'NO\n'
    assert solve('tuesday\ntuesday\n') == 'YES\n'
    assert solve('tuesday\nwednesday\n') == 'NO\n'
    assert solve('tuesday\nfriday\n') == 'YES\n'
    assert solve('tuesday\nsaturday\n') == 'NO\n'
    assert solve('tuesday\nsunday\n') == 'NO\n'
    assert solve('wednesday\nmonday\n') == 'NO\n'
    assert solve('wednesday\ntuesday\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
