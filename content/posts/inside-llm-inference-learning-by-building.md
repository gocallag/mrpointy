---
title: "Inside LLM Inference: Learning by Building"
date: "2026-12-28T00:00:00Z"
slug: "inside-llm-inference-learning-by-building"
draft: false
categories:
  - "AI"
  - "LLM Inference"
---

I’ve spent some time experimenting with local language models, but running an LLM and understanding how it works are two very different things.

It’s easy to call a runtime, send it a prompt, and watch tokens appear. It’s harder to explain what happened between reading the model file and choosing the next token.

So I’m going to build a small inference engine in C#. The goal isn’t to replace an established runtime or compete on speed. It’s to make the steps visible: read a model, understand its tensors, implement the operations, and follow the computation all the way to generated text.

## The inference pipeline

An inference engine turns a model file and a prompt into generated text. At a high level, it performs these steps:

1. **Load the model.** Read the GGUF container, metadata, tensor descriptions, and weight data.
2. **Prepare the prompt.** Convert its text into tokens and look up the corresponding embedding vectors.
3. **Run the model blocks.** Pass embeddings through the model’s architecture-specific operations to produce activations. TinyStories provides a conventional LLaMA-style transformer example; Escarpment provides a contrasting custom architecture with different processing units.
4. **Predict the next token.** Convert the final activations into logits, a distribution over the vocabulary.
5. **Choose a token.** Apply sampling rules or a deterministic policy to the distribution.
6. **Generate repeatedly.** Add the chosen token to the context and repeat the computation to produce more text.

The steps are not always completely independent. Inference runtimes cache intermediate results, reuse previously calculated context, and apply specialised kernels to keep memory transfers and arithmetic efficient. The glossary below defines general concepts; the articles will show how standard transformer blocks relate to the model-specific processing units found in Escarpment.

![Inference pipeline from prompt and model-specific tokenization through either standard TinyStories transformer blocks or Escarpment-specific mixers and experts, then output mapping, sampling, and state update.](/images/inference-pipeline.png)

The two processing paths are alternatives, not consecutive stages. Tokenization and state handling are also model-specific; the output mapping may reuse the embedding weights.

## Terminology

The articles use the following terms:

<table class="terminology-table">
  <thead>
    <tr><th scope="col">Term</th><th scope="col">Meaning</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Model</th><td>A collection of learned numerical parameters, usually stored as tensors, that encode a language model’s behaviour.</td></tr>
    <tr><th scope="row">Inference</th><td>Running a trained model to produce output; in this series, producing text one token at a time.</td></tr>
    <tr><th scope="row">GGUF</th><td>A binary model container format used by GGML-based runtimes. It combines a header, metadata, tensor descriptors, alignment, and tensor data in one file.</td></tr>
    <tr><th scope="row">Metadata</th><td>Typed descriptive information stored inside GGUF, such as architecture names, dimensions, vocabulary details, and the model’s source configuration.</td></tr>
    <tr><th scope="row">Tensor</th><td>A multidimensional array of numbers. A vector is a one-dimensional tensor, a matrix is two-dimensional, and weights are commonly stored in higher-level combinations of these structures.</td></tr>
    <tr><th scope="row">Tensor shape</th><td>The dimensions of a tensor, such as <code>[4096, 4096]</code> for a matrix with 4096 rows and 4096 columns.</td></tr>
    <tr><th scope="row">Data type</th><td>The binary representation used for tensor values. F32 uses 32-bit floating-point values; Q8_0 stores blocks of signed 8-bit values with a shared scale.</td></tr>
    <tr><th scope="row">Quantisation</th><td>Storing model weights with fewer bits to reduce memory use and, in many implementations, improve throughput. It introduces approximation because each stored value represents an original range or value with limited precision.</td></tr>
    <tr><th scope="row">Dequantisation</th><td>Converting quantised weight values into a higher-precision representation before or during an operation. Some runtimes perform the conversion inside specialised kernels rather than materialising a complete dequantised tensor.</td></tr>
    <tr><th scope="row">Tensor engine</th><td>The code that performs tensor operations such as copying, matrix multiplication, normalisation, and element-wise arithmetic.</td></tr>
    <tr><th scope="row">Activation</th><td>Intermediate values produced while a model is being evaluated. Activations are derived by applying the model’s operations to embeddings and earlier activation values.</td></tr>
    <tr><th scope="row">Tokenisation</th><td>Splitting text into the model’s vocabulary units and converting it to token IDs. Tokenisation also covers special control tokens and the rules for joining or splitting text back into readable output.</td></tr>
    <tr><th scope="row">Vocabulary</th><td>The complete set of token values recognised by a model. A token can represent a word, part of a word, punctuation, whitespace, or a special control sequence.</td></tr>
    <tr><th scope="row">Token</th><td>A numerical input or output unit representing a piece of text. It is not necessarily a whole word.</td></tr>
    <tr><th scope="row">Embedding</th><td>A learned vector that represents a token or position in a form suitable for model arithmetic.</td></tr>
    <tr><th scope="row">Transformer</th><td>A neural-network architecture made from repeated blocks that mix information across tokens and transform it through learned operations. Individual model architectures can use different block designs.</td></tr>
    <tr><th scope="row">Model-specific processing unit</th><td>A block or other unit defined by a model architecture. It may combine operations that do not match the standard transformer-block pattern.</td></tr>
    <tr><th scope="row">RMSNorm</th><td>Root Mean Square normalisation: a layer that scales a vector based on the root mean square of its values, improving numerical stability and constraining activation size.</td></tr>
    <tr><th scope="row">Attention</th><td>An operation that compares token representations and combines information according to relevance. In a causal language model, generated tokens are prevented from attending to future tokens.</td></tr>
    <tr><th scope="row">RoPE</th><td>Rotary Position Embedding: an encoding technique that represents token position by rotating pairs of values, helping the model distinguish and compare positions.</td></tr>
    <tr><th scope="row">Feed-forward network</th><td>A position-independent set of learned transformations applied to each token representation after attention.</td></tr>
    <tr><th scope="row">Logits</th><td>Raw numeric scores produced for possible next tokens. Logits are not probabilities until a function such as softmax converts them into a distribution.</td></tr>
    <tr><th scope="row">Softmax</th><td>A function that converts logits into positive values that sum to one, allowing them to be interpreted as relative probabilities.</td></tr>
    <tr><th scope="row">Sampling</th><td>Selecting the next token from the model’s probability distribution. Greedy sampling chooses the highest-probability token; stochastic strategies introduce controlled randomness.</td></tr>
    <tr><th scope="row">Context</th><td>The prompt, previously generated tokens, and any relevant chat or system text considered when producing the next token.</td></tr>
    <tr><th scope="row">KV cache</th><td>Stored key and value tensors for earlier tokens in an attention computation. It avoids recalculating those tensors during generation; other architectures may also need different kinds of persistent state.</td></tr>
    <tr><th scope="row">Autoregressive generation</th><td>Repeated next-token prediction, where every chosen token becomes part of the input used to produce the following token.</td></tr>
    <tr><th scope="row">SIMD</th><td>Single Instruction, Multiple Data: CPU instructions that process several values at once. SIMD can accelerate element-wise and linear-algebra operations.</td></tr>
    <tr><th scope="row">Memory bandwidth</th><td>The rate at which data can move between memory and the processor. LLM inference is often limited as much by data movement as by arithmetic throughput.</td></tr>
    <tr><th scope="row">Profiling</th><td>Measuring implementation behavior, including execution time, memory traffic, and hardware utilisation, to identify actual bottlenecks.</td></tr>
    <tr><th scope="row">llama.cpp</th><td>An established C/C++ inference runtime for local models. It provides optimised implementations, hardware backends, quantised operations, and many practical model-format and generation features.</td></tr>
  </tbody>
</table>

## What this series will cover

The series uses two small models for different teaching purposes:

- **TinyStories 15M** is the conventional LLaMA-style reference for explaining transformer blocks. Its pinned GGUF reports six blocks, 288-wide embeddings, a 32,000-token vocabulary, and a 128-token context. [Download `stories15M.gguf`](https://huggingface.co/Arkavo/tinystories-15m/resolve/5b4f9e1c94a559b40911a2c273a31a2dcb8dc5c2/stories15M.gguf) · [Model files](https://huggingface.co/Arkavo/tinystories-15m/tree/5b4f9e1c94a559b40911a2c273a31a2dcb8dc5c2)
- **EscarpmentLLM-100M base** shows how an architecture can use model-specific processing units. The GGUF metadata identifies a custom `escarpment` architecture with a 512-token context, 512-wide embeddings, and eight blocks. The model card says those blocks are reused twice. The F32 and Q8_0 files are pinned to one revision:
  - [Base F32 GGUF (402,852,128 bytes)](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/resolve/9465a1726b2e3e401a062f392bfea8009e06e97d/gguf/EscarpmentLLM-100M-base-F32.gguf)
  - [Base Q8_0 GGUF (108,513,344 bytes)](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/resolve/9465a1726b2e3e401a062f392bfea8009e06e97d/gguf/EscarpmentLLM-100M-base-Q8_0.gguf)
  - [Model card and files](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/tree/9465a1726b2e3e401a062f392bfea8009e06e97d) · [File checksums](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/blob/9465a1726b2e3e401a062f392bfea8009e06e97d/checksums.json)

The series is planned as ten parts:

| Part | Article | Technical focus |
|---|---|---|
| 1 | Inside a GGUF File | Binary structure, metadata, and tensor descriptors |
| 2 | From Bytes to Tensors | Memory layout, shapes, F32 values, and tensor bounds |
| 3 | Understanding Quantisation | Q8_0 blocks and dequantisation |
| 4 | Building a Tensor Engine in C# | Matrix multiplication, SIMD, and numerical precision |
| 5 | How Text Becomes Numbers | Tokenisation, vocabulary, and embeddings |
| 6 | Transformer Blocks and Model-Specific Units | Standard LLaMA-style block and Escarpment-specific processing |
| 7 | Predicting the Next Token | Logits, softmax, and sampling |
| 8 | Making Inference Stateful | Context, KV caching, and autoregressive generation |
| 9 | Making It Faster | SIMD, memory bandwidth, threading, and profiling |
| 10 | What llama.cpp Does Differently | Performance comparison and architectural lessons |

## How each part will work

Each article will begin with a concrete problem, explain the concepts and mathematics needed to solve it, then work through a C# implementation. I’ll use the model that best illustrates the topic, show actual output and measurements, and finish with what the experiment taught me and what question comes next. Where results are compared, I’ll keep model, tokenizer, and settings matched.

That last part matters. A code sample is not proof that an inference engine works, and a timing without its model, machine, and settings is not a useful benchmark. I want to show the checks and the mistakes along with the successful results.

## Understanding, not performance

The finished engine will be small and deliberately straightforward. TinyStories offers a familiar architecture for learning the conventional transformer path; Escarpment demonstrates why a runtime must also implement each model’s specific operations. Performance comparisons will be made only between runs of the same model artifact and settings, not between the two unlike models.

The real objective is to replace “the runtime did it” with an explanation of what the runtime did: how bytes become tensors, how tensors become activations, and how activations become the next token.

## What’s next

We’ll start at the beginning: opening a GGUF file and discovering what it contains before attempting to interpret a single weight.

## Series navigation

Next: Part 1 — Inside a GGUF File (comimg soon)
