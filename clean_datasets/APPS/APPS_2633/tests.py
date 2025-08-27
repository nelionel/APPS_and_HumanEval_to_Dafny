import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'calculateMinimumHP'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]) == 7
    assert fn([[0]]) == 1
    print('OK')

if __name__ == '__main__':
    main()
