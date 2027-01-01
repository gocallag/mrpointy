---
title: "Inside a GGUF File"
date: "2027-01-01T00:00:00Z"
slug: "inside-a-gguf-file"
draft: false
categories:
  - "AI"
  - "LLM Inference"
---

## The problem: what are we actually loading?

I've been experimenting with running language models locally for a while now, mostly using tools like llama.cpp. Loading a GGUF file is straightforward enough, but I realised I didn't really understand what was happening between opening the file and getting a response back.

So I decided to start at the beginning.

Before I can do anything useful with the weights, I need to know what's actually in the file. How does it describe the model? Where are the tensors stored? How do I find them? And how much can I work out without knowing anything about the model's architecture?

Fortunately, GGUF is reasonably well documented. It's a binary container with a header, metadata, tensor descriptions and the actual weight data.

I'm going to build a small C# reader, point it at two quite different models, and see what falls out. No inference yet. Just getting the bytes into something I can understand.

The [GGUF format specification](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md) is the reference for the complete file layout and metadata types.

The series uses two GGUF models for different purposes: TinyStories 15M as a conventional LLaMA-style transformer example, and EscarpmentLLM-100M base in F32 and Q8_0 as a custom-architecture and quantisation example. GGUF describes the container; it does not make the architectures interchangeable.

## What's actually inside the file?

The file begins with the four-byte `GGUF` magic value. In the versions we target, the header then gives a version number, a tensor count, and a metadata-entry count. GGUF is normally little-endian, which is what this reader supports. Big-endian GGUF is possible too, if you've got a spare mainframe lying around, but I'm leaving that problem for another day. Metadata entries have a key, a value-type tag, and a value; tensor descriptors have a name, dimensions, a GGML type, and an offset into the tensor-data region.

Fortunately, the layout isn't particularly complicated. At least until we get to the tensor data:

```text
magic | version | tensor count | metadata count
metadata entries
tensor descriptors
alignment padding
tensor data
```
The specification goes into considerably more detail, but that's enough to get started.

![GGUF v3 file structure diagram](https://github.com/ggerganov/ggml/assets/1991296/c3623641-3a1d-408e-bfaf-1b7c4e16aa63)

*Diagram by [@mishig25](https://github.com/mishig25), from the [GGUF specification](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md).*

Metadata values are tagged and can include strings, numbers, booleans, and arrays. 

Tensor offsets are relative to the beginning of tensor data, not to the start of the file. The data section is aligned; `general.alignment` describes the alignment when present, and GGUF defines a default. Tensor names and metadata keys are useful clues, but the file format does not make every model architecture identical - which is why i'm looking at two different architectures within the same GGUF container format.

## The implementation: parse the directory, not the weights

The starter GGUF reader is a single-file C# console program. The implementation is at [`ggufReader/Program.cs`](https://github.com/gocallag/infer/blob/97fdb9c34337385a195243f307bb85973b8d4d22/ggufReader/Program.cs). The code below is just a snippet from that repository:

```csharp
using System.Text;

if (args.Length != 1)
{
    Console.Error.WriteLine("Usage: ggufreader <model.gguf>");
    return 1;
}

try
{
    var model = GgufReader.Read(args[0]);

    Console.WriteLine($"GGUF version: {model.Version}");
    Console.WriteLine($"Metadata entries: {model.Metadata.Count}");
    Console.WriteLine($"Tensor count: {model.Tensors.Count}");
    Console.WriteLine($"Tensor data starts at: {model.TensorDataOffset}");
    Console.WriteLine();

    Console.WriteLine("METADATA");
    foreach (var (key, value) in model.Metadata)
    {
        string display = value is Array a
            ? $"Array[{a.Length}]"
            : value?.ToString() ?? "null";

        Console.WriteLine($"  {key}: {display}");
    }

    Console.WriteLine();
    Console.WriteLine("TENSORS");

    foreach (var tensor in model.Tensors)
    {
        Console.WriteLine(
            $"  {tensor.Name,-45} " +
            $"[{string.Join(", ", tensor.Dimensions)}] " +
            $"type={tensor.Type} " +
            $"offset={tensor.AbsoluteOffset}");
    }

    return 0;
}
catch (Exception ex) when (
    ex is IOException or
    InvalidDataException or
    NotSupportedException or
    OverflowException)
{
    Console.Error.WriteLine($"Error: {ex.Message}");
    return 1;
}
```

The reader itself accepts GGUF version 3 and uses `BinaryReader` to read the little-endian fields and associated Metadata. 

I'm not trying to build another llama.cpp here. At least not yet. For now, I just want to read the directory and make sense of what the file contains.

There are some deliberate limitations. The reader doesn't calculate the storage size of each tensor or verify that every tensor's data fits inside the file. That's work for the next part, where we'll start reading the actual values.

## The experiment: inspect two architectures

For the first test, I'm using TinyStories 15M. It's a relatively straightforward LLaMA-style model and gives me something familiar to start with.

Then I'll use EscarpmentLLM-100M, which has a rather different architecture. I've pinned the model revisions so the examples remain reproducible as the repositories change.

```bash
curl --fail --location \
  --output stories15M.gguf \
  'https://huggingface.co/Arkavo/tinystories-15m/resolve/5b4f9e1c94a559b40911a2c273a31a2dcb8dc5c2/stories15M.gguf'
curl --fail --location \
  --output EscarpmentLLM-100M-base-F32.gguf \
  'https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/resolve/9465a1726b2e3e401a062f392bfea8009e06e97d/gguf/EscarpmentLLM-100M-base-F32.gguf'
curl --fail --location \
  --output EscarpmentLLM-100M-base-Q8_0.gguf \
  'https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/resolve/9465a1726b2e3e401a062f392bfea8009e06e97d/gguf/EscarpmentLLM-100M-base-Q8_0.gguf'
```

Run the reader against TinyStories first to establish the conventional LLaMA-style baseline, then inspect Escarpment:

```bash
dotnet run -- ../stories15M.gguf
dotnet run -- ../EscarpmentLLM-100M-base-F32.gguf
```

## First read: TinyStories as the LLaMA baseline

Running the reader against `../stories15M.gguf` produced this header and metadata summary:

```text
GGUF version: 3
Metadata entries: 19
Tensor count: 57
Tensor data starts at: 727104

METADATA
  tokenizer.ggml.tokens: Array[32000]
  tokenizer.ggml.scores: Array[32000]
  tokenizer.ggml.token_type: Array[32000]
  tokenizer.ggml.model: llama
  general.architecture: llama
  general.name: llama
  llama.context_length: 128
  llama.embedding_length: 288
  llama.feed_forward_length: 768
  llama.attention.head_count: 6
  llama.attention.head_count_kv: 6
  llama.block_count: 6
  llama.rope.dimension_count: 48
  llama.attention.layer_norm_rms_epsilon: 1E-05
```

The tensor directory repeats the same attention and feed-forward naming pattern across six blocks. A few representative entries from the output are:

```text
TENSORS
  token_embd.weight                             [288, 32000] type=0 offset=727104
  output_norm.weight                            [288] type=0 offset=37591104
  output.weight                                 [288, 32000] type=0 offset=37592256
  blk.0.attn_q.weight                           [288, 288] type=0 offset=74456256
  blk.0.attn_k.weight                           [288, 288] type=0 offset=74788032
  blk.0.attn_v.weight                           [288, 288] type=0 offset=75119808
  blk.0.attn_output.weight                      [288, 288] type=0 offset=75451584
  blk.0.ffn_gate.weight                         [288, 768] type=0 offset=75784512
  blk.0.ffn_down.weight                         [768, 288] type=0 offset=76669248
  blk.0.ffn_up.weight                           [288, 768] type=0 offset=77553984
  ...
  blk.5.attn_q.weight                           [288, 288] type=0 offset=94374336
  blk.5.ffn_up.weight                           [288, 768] type=0 offset=97472064
  blk.5.ffn_norm.weight                         [288] type=0 offset=98356800
```

The full listing contains 57 tensors, all reported with type `0`, which the GGML type definitions identify as F32. Nothing particularly surprising here. We've got a model declaring the llama architecture, six blocks with familiar attention and feed-forward tensor names, 288-wide embeddings, and a 32,000-token vocabulary.

That's a useful starting point. Now let's look at something a little different.

## Second read: Escarpment's F32 model

Running the reader against `../EscarpmentLLM-100M-base-F32.gguf` produced:

```text
GGUF version: 3
Metadata entries: 42
Tensor count: 167
Tensor data starts at: 1732384
```

The metadata identifies the architecture and important model dimensions:

```text
general.architecture: escarpment
general.name: EscarpmentLLM-100M base
general.file_type: 0
escarpment.context_length: 512
escarpment.embedding_length: 512
escarpment.block_count: 8
escarpment.feed_forward_length: 544
escarpment.expert_count: 8
escarpment.expert_used_count: 2
escarpment.expert_shared_count: 1
escarpment.attention.head_count: 8
escarpment.attention.head_count_kv: 2
escarpment.vocab_size: 50000
escarpment.stage: base
escarpment.precision: F32
escarpment.tied_output: True
escarpment.loop_count: 2
tokenizer.ggml.model: gpt2
tokenizer.ggml.pre: gpt-2
tokenizer.ggml.tokens: Array[50000]
tokenizer.ggml.merges: Array[49739]
```

The tensor names and shapes also differ from the familiar LLaMA naming pattern:

```text
TENSORS
  embed.weight                                  [512, 50000] type=0 offset=1732384
  layers.0.mix.conv.weight                      [4, 1, 1536] type=0 offset=104132384
  layers.0.mix.qkv.weight                       [512, 1536]  type=0 offset=106254368
  layers.0.moe.experts.down.weight              [544, 512, 8] type=0 offset=109432864
  layers.0.moe.experts.up.weight                [512, 1088, 8] type=0 offset=118345760
  layers.0.moe.router.weight                    [512, 8]     type=0 offset=136171552
  layers.3.mix.index.weight                     [512, 192]   type=0 offset=217733664
  ...
  norm.weight                                   [512]        type=0 offset=401799456
  read.gates.0.weight                           [2048, 64]   type=0 offset=401801504
```

Summarizing this.

| Information | Source | How we know |
|---|---|---|
| GGUF version 3 | File header | Explicit `version` field |
| 42 metadata entries | File header | Explicit metadata count |
| 167 tensors | File header | Explicit tensor count |
| Tensor data starts at 1732384 | Reader calculation | Aligned position after descriptors |
| Escarpment architecture | Metadata | `general.architecture` |
| Context length 512 | Metadata | `escarpment.context_length` |
| Embedding width 512 | Metadata | `escarpment.embedding_length` |
| Eight blocks | Metadata | `escarpment.block_count` |
| Eight experts, two selected | Metadata | `escarpment.expert_count` and `escarpment.expert_used_count` |
| 50,000 vocabulary entries | Metadata | `escarpment.vocab_size` and tokenizer arrays |
| Two block loops | Metadata | `escarpment.loop_count`; the model card says the eight blocks are reused |
| F32 tensor storage | Tensor descriptors | GGML type code `0` maps to `GGML_TYPE_F32` |


Well, that's rather different.

We've got a 50,000-token vocabulary, eight blocks, mixture-of-experts tensors and several different mixer-related parameters. Not quite the familiar LLaMA layout.

And that's the interesting bit. GGUF tells me what these tensors are, how large they are and where to find them. But their names alone don't tell me how the model uses them.

That'll become important when I start implementing inference.

All 167 descriptors reported type `0`, so this F32 file stores its tensors as F32 rather than using a quantised type. The Q8_0 version is a separate file. I'll return to it when looking at quantisation.

## What’s next

Now that the file can describe its tensors, the next post follows an F32 tensor from its descriptor to its bytes and turns the stored values into C# numbers.

## Series navigation

[Previous: Part 0 — Inside LLM Inference: Learning by Building](/inside-llm-inference-learning-by-building/) · Next: Coming Soon <!-- [Next: Part 2 — From Bytes to Tensors](/from-bytes-to-tensors/) -->
