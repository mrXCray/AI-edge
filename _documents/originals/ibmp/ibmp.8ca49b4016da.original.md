[Original](https://research.ibm.com/publications/non-expanding-gated-continued-fraction-architecture-for-feedforward-layers-in-language-models)

[NeurIPS 2026](https://research.ibm.com/publications?source-instance=25652)

Conference paper

06 Dec 2026

# Non-Expanding Gated Continued Fraction Architecture for Feedforward Layers in Language Models

## Abstract

Recent work has shown that continued fraction inspired neural architectures (CoFrGeNets) can be highly parameter efficient yet performant for language modeling. In this work, we revisit continued fraction-based channel mixing with the goal of improving its performance and simplifying integration into standard pre-training protocols for language models. We achieve this by two simple yet critical contributions: i) we propose a novel non-expanding gated continued fraction inspired
architectural component to replace feedforward layers in established language model architectures that may use vanilla multilayer perceptrons or gated linear units or (vanilla/gated) experts in mixture-of-experts (MoE) type architectures. ii) We propose a way to re-implement divisions – the non-linearity in these architectures – in terms of logarithms and exponentials. By experimenting on different language modeling architectures such as GPT-2, Llama-3, Mamba-2 and (nano) Llama-MoE we find that our proposed architecture performs similarly or significantly better than the continued fraction architecture proposed in prior work along with having higher throughput. In addition, our re-implementation of divisions makes training of deeper CoFrGeNets stable without the need for incremental training which was proposed in prior work as a means to stabilize training, but added notable complexity to existing large language model training implementations.

## Conference date

06 Dec 2026

## Publication

[NeurIPS 2026](https://research.ibm.com/publications?source-instance=25652)

## Authors

- [Amit Dhurandhar](https://research.ibm.com/people/amit-dhurandhar)
- [Vijil Vijil](https://research.ibm.com/publications?author=18831)
- [Karthikeyan Natesan Ramamurthy](https://research.ibm.com/people/karthikeyan-natesan-ramamurthy)
- [Dennis Wei](https://research.ibm.com/people/dennis-wei)
- [Rahul Nair](https://research.ibm.com/people/rahul-nair)

IBM-affiliated at time of publication

## Topics

- [Generative AI](https://research.ibm.com/publications?tag=generative-ai)
