from pathlib import Path
import nbformat
from nbclient import NotebookClient
for path in sorted(Path('labs').glob('*.ipynb')):
    print('Executing', path, flush=True)
    nb = nbformat.read(path, as_version=4)
    NotebookClient(nb, timeout=300, kernel_name='python3', resources={'metadata': {'path': str(path.parent.resolve())}}).execute()
    nbformat.write(nb, path)
