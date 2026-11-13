"""Read an exactly preserved canonical from the portable content-addressed pack."""
import json
from pathlib import Path
from collections.abc import Mapping
import zarr

class Store(Mapping):
    def __init__(self,root,scene):
        self.root=Path(root)
        self.entries=json.loads((self.root/'core/scenes'/f'{scene}.json').read_text())['entries']
    def __iter__(self):return iter(self.entries)
    def __len__(self):return len(self.entries)
    def __getitem__(self,key):
        h=self.entries[key]['sha256']
        return (self.root/'core/blobs'/h[:2]/h).read_bytes()

def read_canonical(root,scene):
    return zarr.open_consolidated(zarr.storage.KVStore(Store(root,scene)),mode='r')
