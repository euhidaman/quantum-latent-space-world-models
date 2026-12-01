"""Explicit base submissions and only their approved Nibi automatic routes."""
ROUTES = {
    ('rrg-lajoiepy_cpu', 'cpubase_bycore_b1'): 'cpubackfill',
    ('rrg-lajoiepy_gpu', 'gpubase_bygpu_b1'): 'gpubackfill',
}
AUTHORIZATION = 'archive/routing_authorization_20261020T020934Z/authorization.txt'


def approved_routes(account, requested_partition):
    try:
        automatic = ROUTES[(account, requested_partition)]
    except KeyError as exc:
        raise ValueError('unapproved submission account/base partition') from exc
    return (requested_partition, automatic)


def validate_actual_route(account, requested_partition, actual_partition):
    allowed = set(approved_routes(account, requested_partition))
    actual = actual_partition.split(',')
    if not actual_partition or len(actual) != len(set(actual)) or not set(actual) <= allowed:
        raise ValueError('unapproved or malformed scheduler route')
    # Pending jobs may list both; terminal accounting may name either one.
    return actual


def validate_gpu_type(requested_gpus, tres):
    """The pilot authorizes full H100 allocations, not another GPU subtype."""
    typed = {k: v for k, v in tres.items() if k.startswith('gres/gpu:')}
    expected = {'gres/gpu:h100': str(requested_gpus)} if requested_gpus else {}
    if typed != expected:
        raise ValueError('allocated GPU subtype differs from approved full H100')
