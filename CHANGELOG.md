# Changelog

All notable changes to `nirs4all-providers` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Earlier versions are described in the
[GitHub releases](https://github.com/GBeurier/nirs4all-providers/releases).

## [0.4.0] - Unreleased

`nirs4all-repository` is now `nirs4all-recipes`. The provider of the recipes follows, and the old
names are refused.

| | Old name | New name |
| --- | --- | --- |
| Provider id | `repository` | `recipes` |
| Extra | `nirs4all-providers[repository]` | `nirs4all-providers[recipes]` |
| Backing | `nirs4all-repository>=0.1,<0.2` | `nirs4all-recipes>=0.3,<0.4` |
| Module | `nirs4all_providers.repository` | `nirs4all_providers.recipes` |
| Contract | `repository_index.v1` | `recipes_index.v2` |
| Contract example | `repository_index.example` | `recipes_index.example` |
| Keys of the index | `repository`, `repository_version` | `catalog`, `catalog_version` |
| Boundary in the release gate report | `providers-serve-datasets-repository-only` | `providers-serve-datasets-recipes-only` |

`PipelineProvider` keeps its name and its methods.

`nirs4all_providers.server` is new: `push_archive`, `push_results`, `fetch_archive`, `pull_scores` and
`pull_public_scores` come from the Python package `nirs4all`, which no longer has them. The arguments and
the replies are the same.

The `io` extra accepts `nirs4all-io>=0.8,<0.9`, in place of `>=0.4,<0.5`.

The `datasets` extra accepts `nirs4all-datasets>=0.5,<0.6`, in place of `>=0.4,<0.5`.
