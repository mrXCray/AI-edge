[Original](https://news.mit.edu/2026/designing-deep-learning-models-require-less-memory-power-when-deployed-1209)

When creating deep-learning models, engineers are often forced to use certain model designs because they are easier to train — even if the model, once deployed, is less efficient or less interpretable (meaning its reasoning is difficult for a human to discern).

A new AI training method can eliminate this constraint. Developed by researchers at MIT and other organizations, it enables engineers to transfer one deep-learning model architecture over to another that’s better-suited or more efficient for deployment, while preserving the performance of the original model.

For instance, ingestible health monitors don’t typically have enough computational power or battery capacity to deploy deep-learning models locally for analyzing incoming patient data. This forces devices to transmit sensitive health information to a cloud server, raising privacy concerns and causing latency that slows the flow of data that may indicate early symptoms.

The new training method could allow engineers to match the analytical performance of a massive deep-learning model with a smaller, faster, more efficient model that can be directly deployed on the medical device.

The technique uses the original deep-learning architecture as a guide. For instance, it might replace the complex inner workings of a transformer model, like those that power Claude and Gemini, with a simpler neural network architecture. This method can also convert the guide architecture into a model that is optimized for a certain piece of hardware, like an industrial sensor or wearable device, or one that is more interpretable for a high-stakes application where it is important for users to understand how the model made its decisions.

Interestingly, the researchers found this guide architecture doesn’t even need to be trained for the new model’s task to impart performance benefits.

Using this technique, engineers could reduce the amount of time, money, and electricity required for AI training while developing models that are more suitable for their intended tasks.

“We wanted to reduce the tradeoffs that people must make between their desires for efficiency and transparency, and the ultimate goal of performance. There are AI network designs we abandoned in the past that have some features we want with regards to efficiency and transparency,” says Vighnesh Subramaniam, an electrical engineering and computer science (EECS) graduate student at MIT and lead author of a [paper describing this technique](https://arxiv.org/pdf/2512.04198). “Rather than trying to keep building new hardware, why not dust off these network designs from the past?”

Subramaniam is joined on the paper by Colin Conwell, a former postdoc at Johns Hopkins University who is now a research scientist at the AI research lab After Thought; Boris Katz, a principal research scientist in the Computer Science and Artificial Intelligence Laboratory (CSAIL) at MIT; Andrei Barbu, a former CSAIL research scientist who is now a principal research scientist at Amazon; and senior author Brian Cheung, an assistant professor at the University of California at San Francisco. The research will be presented at the Conference on Neural Information Processing Systems.

**Transforming transformers**

Neural networks are AI models built from interconnected layers of nodes, or neurons, that process input data. A transformer is a neural network architecture that forms the backbone of popular deep-learning systems, from personal AI assistants to language translation tools.

While transformers excel at performing complex tasks, this network architecture requires massive amounts of memory and power to train and deploy.

Prior AI architectures used less-complex computations, making them more efficient to deploy. But they were more difficult to train than transformers and couldn’t match their performance, Subramaniam explains.

But [recent research](https://arxiv.org/pdf/2405.07987) (led, in part, by MIT Associate Professor Phillip Isola and his collaborators) shows that radically different AI architectures seem to learn similar internal representations, which is how they convert and process input data.

Inspired by this idea, the researchers sought to develop a method that would incrementally transfer a guide network’s internal components to a smaller target network that could be deployed more efficiently.

The researchers named their method [Network of Theseus](https://arxiv.org/pdf/2512.04198) (NoT) after the “Ship of Theseus,” a philosophical thought experiment that asks: If the rotting planks in the Greek hero Theseus’ old ship are incrementally replaced one at a time, is it still the same ship?

“Neural networks are very similar to boats in the sense that you have components, or parts, and you can replace them one at a time. But to do that replacement, we had to figure out the best way to make sure the target network doesn’t deviate from the transformer’s internal computations,” Subramaniam says.

Using NoT, an engineer starts with a guide network, which may be a powerful transformer architecture that is easy to train. Then they transfer the guide’s inner workings to a target network by replacing its layers one at a time.

To ensure the transfer maintains performance, the researchers use metrics that determine the similarity between representations in each pair of layers. They train the target to learn these representations by maximizing the similarity metric.

In the end, NoT yields a new AI network that has inherited the guide network’s internal workings for processing data. The engineer can then fine tune the target network with data for their use case.

“With Theseus, the target network is much more flexible than it was before. We can improve things dramatically, both in terms of fine tuning downstream on your data, and also with your ability to deploy efficiently on those data,” Subramaniam says.

**A task-agnostic approach**

Interestingly, the researchers found the guide network doesn’t need to be trained for the task the target network is intended to perform. Engineers can randomly generate a guide network, convert it to a new architecture, and see nearly the same performance.

“We are still trying to get to the bottom of why this is true. But what is exciting about that finding is that you don’t need to know anything about the task your target model is going to do to reap the benefits,” Subramaniam says.

This eliminates the need for engineers to spend a great deal of time and money training a transformer so they can apply the NoT method to a target architecture.

When tested, NoT boosted performance of target networks by about 22 percent compared to randomly replacing the layers. With NoT, smaller networks matched the performance of transformers and complex image processing architectures called convolutional neural networks.

“Computational efficiency is one benefit of our method, but we are also demonstrating that we can fundamentally change the types of computations a neural network performs. This is particularly exciting because it allows us to revisit architectures that the research community may have abandoned because they were difficult to train, rather than because they were inherently incapable,” Subramaniam says.

In the future, the researchers plan to expand NoT training to more architectures and enhance the replacement process to improve the performance of the target model. They also want to run experiments with NoT on real edge devices.

This research was funded, in part, by the U.S. Defense Advanced Research Projects Agency (DARPA), the National Science Foundation (NSF), the MIT-IBM Computing Research Lab, the U.S. Air Force Artificial Intelligence Accelerators, and the U.S. Air Force Office of Scientific Research.
