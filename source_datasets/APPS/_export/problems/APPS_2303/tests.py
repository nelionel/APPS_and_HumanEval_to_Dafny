import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'reverseWords'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn('the sky is blue') == 'blue is sky the'
    assert fn('  hello world  ') == 'world hello'
    assert fn('a good   example') == 'example good a'
    assert fn('  Bob    Loves  Alice   ') == 'Alice Loves Bob'
    assert fn('Alice does not even like bob') == 'bob like even not does Alice'
    print('OK')

if __name__ == '__main__':
    main()
