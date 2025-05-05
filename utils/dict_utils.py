import collections.abc


def update_dict(d, u):
    """to update all the key, values in a dict from another dict
    link : https://stackoverflow.com/questions/3232943/update-value-of-a-nested-dictionary-of-varying-depth
    d: dict
    u: update
    """
    for k, v in u.items():
        if isinstance(v, collections.abc.Mapping):
            d[k] = update_dict(d.get(k, {}), v)
        else:
            d[k] = v
    return d
