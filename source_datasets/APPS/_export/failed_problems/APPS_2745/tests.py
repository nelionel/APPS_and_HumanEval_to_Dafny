import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'findSubstring'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn('"barfoothefoobarman', ['"foo', '"bar"']) == [0, 9]
    assert fn('"wordgoodgoodgoodbestword"', ['"word"', '"good"', '"best"', '"word"']) == []
    assert fn('"barfoofoobarthefoobarman"', ['"bar"', '"foo"', '"the"']) == [6, 9, 12]
    print('OK')

if __name__ == '__main__':
    main()
