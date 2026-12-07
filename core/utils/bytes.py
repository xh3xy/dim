KiB = 1024 ** 1
MiB = 1024 ** 2
GiB = 1024 ** 3
TiB = 1024 ** 4
PiB = 1024 ** 5

HUMAN_READABLE_SIZE = { KiB, MiB, GiB, TiB, PiB }

def as_human_readable(
    num_bytes: int,
    precision: int = 1,
) -> str:
    units = ['B', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB', 'EiB']

    magnitude = 0
    remainder = num_bytes

    while remainder >= 1024:
        if magnitude + 1 < len(units):
            magnitude += 1
            remainder /= 1024
        else:
            break

    return f'{remainder:.{0 if magnitude == 0 else precision}f} {units[magnitude]}'

#func hexOrBufferToBase64