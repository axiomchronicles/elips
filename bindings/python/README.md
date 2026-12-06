# ELIPS (Python Bindings)

Embedded Local Index & Persistence System (ELIPS) Python package.

ELIPS is an in-process vector and document retrieval engine built in C++23 with native Python bindings. It keeps the embedded deployment model of SQLite, but adds ANN indexes, typed metadata filters, first-class document lineage, hybrid retrieval, segmented persistence, and optional GPU-backed indexes.

## Installation

### From PyPI
```bash
pip install elips
```

### From Source
```bash
pip install .
```
*Note: Building from source requires a C++23 compatible compiler (GCC 13+ or Clang 17+), CMake >= 3.24, and Ninja.*

## Quick Start

```python
import elips

# Open an ephemeral in-memory client (or PersistentClient("/path/to/db"))
client = elips.Client(dimension=128)

# Access or create a collection
collection = client.get_or_create_collection("documents")

# Add documents with ids and optional metadata
collection.add(
    ids=["doc-1", "doc-2"],
    documents=["alpha design note", "beta incident runbook"],
    metadatas=[{"kind": "design"}, {"kind": "ops"}],
)

# Run semantic search
for hit in collection.query(query_texts="alpha", n_results=2):
    print(hit.key, hit.distance, hit.text, hit.meta)
```

## Features

- **Vector Search**: Optimized HNSW (`graph`) and `exact` index backends.
- **Embedded Deployment**: Simple SQLite-like single-writer/multi-reader lock model.
- **Local Embedding**: Built-in local text embedding using local models.
- **Metadata Filters**: Rich metadata equality filters via `MetadataFilterIndex` and `Filter`.
- **Hybrid Retrieval**: Combine dense semantic search and document retrieval out of the box.
- **Segmented Persistence**: Durable writes with WAL crash recovery and snapshot checkpoints.
- **GPU Acceleration**: Optional Metal backend on Apple Silicon; experimental CUDA/HIP backends on Linux (build from source, not hardware-validated).

## License

ELIPS Python bindings are released under the [MIT License](LICENSE).
