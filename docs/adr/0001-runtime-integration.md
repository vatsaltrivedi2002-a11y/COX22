# ADR 0001: Integrate with existing inference runtimes first

- Status: Accepted for Core 0.1.x
- Date: 2026-12-09

## Context

COX22 is intended to improve the economics and operational behavior of model serving for
Indian AI agencies and small enterprises. Mature runtimes such as vLLM and SGLang already
implement difficult GPU execution primitives, including attention kernels, KV-cache allocation,
and token generation.

Reimplementing those systems before COX22 has a measured customer bottleneck would create a
large maintenance burden and delay validation.

## Decision

COX22 Core 0.1.x is a model-independent gateway and orchestration layer. It will integrate with
OpenAI-compatible endpoints exposed by vLLM, SGLang, and compatible servers. A mock backend will
support development and CI without GPU hardware.

COX22-owned differentiation will be developed behind stable interfaces and measured against
unmodified baseline deployments. Candidate areas include request admission and scheduling,
cache-aware routing, tenant isolation, observability, and cost / goodput accounting.

## Consequences

- The initial Mac development environment does not need CUDA or a local model download.
- Real inference requires a separately running compatible model server.
- GPU kernels, RDMA, disaggregated prefill/decode, and hardware-specific optimizations are later
  research tracks that require suitable Linux GPU infrastructure.
- COX22 must not claim performance gains until reproducible benchmarks demonstrate them.
