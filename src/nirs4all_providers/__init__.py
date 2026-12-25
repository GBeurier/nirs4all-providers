"""nirs4all-providers — dependency-light, soft-importing clients over the ecosystem's optional
dataset and recipe catalogues.

The package owns *no* NIRS, ML, IO, or parsing logic. Each adapter is a thin, uniform client over one
sibling repo's real public API (``nirs4all-datasets`` / ``nirs4all-recipes``), exposed behind the
:class:`ProviderPlugin` contract and discovered through the soft-import :func:`get_provider`. Providers
are **not** controllers and never execute ML or write back to the ecosystem.

The providers only read: no publish/upload and no benchmark or paper facade. Benchmarks and papers stay
in their owning repositories. :mod:`nirs4all_providers.server` holds the functions that send archives and
results to a nirs4all server and read them back; it is not a provider. The optional DatasetPackage
bridge delegates to nirs4all-io and never writes back.
"""
from __future__ import annotations

from ._softimport import ProviderCapabilityUnavailable, ProviderUnavailable, SoftImport, soft_import
from .base import Capabilities, Health, ProviderPlugin, WriteAccess
from .contracts import (
    CONTRACT_SCHEMA_IDS,
    all_provider_descriptors,
    iter_contract_errors,
    load_contract_fixture,
    load_contract_schema,
    provider_descriptor,
)
from .datasets import DatasetPackageCapability, DatasetProvider
from .recipes import PipelineProvider
from .registry import available_providers, get_provider, provider_capabilities, provider_health, provider_ids

__version__ = "0.4.0"

__all__ = [
    "CONTRACT_SCHEMA_IDS",
    "Capabilities",
    "DatasetProvider",
    "Health",
    "PipelineProvider",
    "DatasetPackageCapability",
    "ProviderCapabilityUnavailable",
    "ProviderPlugin",
    "ProviderUnavailable",
    "SoftImport",
    "WriteAccess",
    "__version__",
    "all_provider_descriptors",
    "available_providers",
    "get_provider",
    "iter_contract_errors",
    "load_contract_fixture",
    "load_contract_schema",
    "provider_capabilities",
    "provider_descriptor",
    "provider_health",
    "provider_ids",
    "soft_import",
]
