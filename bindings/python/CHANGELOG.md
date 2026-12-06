# Changelog

All notable changes to the `elips` Python package will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-12-06
### Added
- Chroma-style `Client`/`PersistentClient` and `Collection` (`add`/`upsert`/`get`/`update`/`delete`/`query`) APIs with arbitrary string IDs
- FAISS-style Python Index classes (`IndexFlat`, `IndexIVFFlat`, `IndexIVFPQ`, `IndexIVFScalarQuantizer`, `IndexHNSW`, `index_factory`) and standalone `bf_knn`
- Typed native exceptions (`DimensionMismatchError`, `NotTrainedError`, `CollectionNotFoundError`, `BackendUnavailableError`) and device selection API (`has_gpu`, `accelerators()`)

### Fixed
- Bundled `elips_kernels.metallib` inside macOS wheels and excluded prebuilt binaries from source distributions
- Exposed CPU `bf_knn` fallback and `gpu_info()`/`gpu_stats()` on CPU-only builds

## [1.0.0] - 2026-06-22

### Added
- Native C++23 core compilation via CMake integration in `setup.py`.
- Modern Python facades: `connect()`, `Engine`, `Arena`, `Hit`, `Row`.
- Built-in local text embedder support with automatic default provisioning.
- HNSW and Exact vector indices support.
- Scoped query and transaction facades with auto-commit.
- Metadata filters and acceleration.
- WAL durability configurations (paranoid, standard, relaxed, ephemeral).
- Apple Metal GPU acceleration support on macOS.
- Complete Python packaging metadata (`pyproject.toml`, `setup.py`).
- Automatic CI linting with Ruff and build verification.
