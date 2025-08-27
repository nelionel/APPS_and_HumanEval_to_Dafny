import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "import math\nimport sys\n\narrival, departure, time_per_client = [int(x) for x in input().split()]\nnum_clients = int(input())\nif num_clients > 0:\n\tclients_arrival = [int(x) for x in input().split()]\nelse:\n\tprint(arrival)\n\treturn\n\nbest_time = None\n\ncurrent_time = arrival\nclients_at_queue = 0\n\nclient_to_arrive = 0\nclient_wait_time = [math.inf for client in clients_arrival]\nclient_to_leave = 0\n\nwhile current_time <= departure - time_per_client:\n\twhile client_to_arrive < num_clients and clients_arrival[client_to_arrive] <= current_time:\n\t\tclients_at_queue += 1\n\t\tclient_to_arrive += 1\n\n\tif clients_at_queue == 0:\n\t\tbest_time = current_time\n\t\tbreak\n\telse:\n\t\tclients_at_queue -= 1\n\t\tclient_wait_time[client_to_leave] = current_time - clients_arrival[client_to_leave]\n\t\tclient_to_leave += 1\n\n\t\tcurrent_time += time_per_client\n\n\n\nwhile (best_time is None or best_time < 0) and len(client_wait_time) > 0:\n\thappiest_client = client_wait_time.index(min(client_wait_time))\n\tbest_time = clients_arrival[happiest_client] - 1\n\n\tif best_time < 0:\n\t\tclient_wait_time = client_wait_time[happiest_client+1:]\n\t\tclients_arrival = clients_arrival[happiest_client+1:]\n\n\nprint(best_time)"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
