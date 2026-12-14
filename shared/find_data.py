import glob, os, zipfile

def find_data(root=None, **patterns):
    """Find data files by name in Colab (or locally). Unzips archives once."""
    skip_drive = root is None
    root = root or ('/content' if os.path.isdir('/content') else '.')

    for z in glob.glob(os.path.join(root, '*.zip')):
        target = os.path.join(root, 'data', os.path.splitext(os.path.basename(z))[0])
        if not os.path.isdir(target):          # don't re-extract on every run
            with zipfile.ZipFile(z) as f:
                f.extractall(target)
            print('unzipped', z)

    files = [p for p in glob.glob(os.path.join(root, '**', '*'), recursive=True)
             if os.path.isfile(p) and not (skip_drive and '/drive/' in p)]

    found = {}
    for name, test in patterns.items():
        hits = sorted((p for p in files if test(os.path.basename(p).lower())), key=len)
        found[name] = hits[0] if hits else None
        print(f'{name:>6}: {found[name]}')
    return found

# This competition
paths = find_data(
    train=lambda n: n == 'train.csv',
    test=lambda n: n == 'test.csv',
    sub=lambda n: 'submission' in n,
)
