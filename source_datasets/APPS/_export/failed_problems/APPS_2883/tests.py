import importlib

def get_func():
    mod = importlib.import_module('solution')
    fn_name = 'merge'
    if hasattr(mod, fn_name):
        return getattr(mod, fn_name)
    if hasattr(mod, 'Solution'):
        obj = mod.Solution()
        if hasattr(obj, fn_name):
            return getattr(obj, fn_name)
    raise AttributeError(f'Function {fn_name} not found in solution module')

def main():
    fn = get_func()
    assert fn([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert fn([[1, 4], [4, 5]]) == [[1, 5]]
    print('OK')

if __name__ == '__main__':
    main()
