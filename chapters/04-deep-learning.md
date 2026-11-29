# Chapter 4. Artificial Neural Networks and Deep Learning in Groundwater Studies

## Learning objectives

Describe neurons, backpropagation and training; distinguish MLP, CNN and RNN/LSTM representations; build reproducible neural networks for groundwater forecasting and spatial prediction; identify overfitting and appropriate regularization.

## Course contents

The following lessons follow the approved syllabus in its original sequence. Each has scientific notes, a groundwater example, an exercise and linked readings.

1. [4.1. Fundamentals and architecture of artificial neural networks](04-01.md)
2. [4.2. Feedforward neural networks and multilayer perceptrons](04-02.md)
3. [4.3. Deep neural networks and learning mechanisms](04-03.md)
4. [4.4. Convolutional neural networks (CNNs) for spatial data analysis](04-04.md)
5. [4.5. Recurrent neural networks (RNNs) and long short-term memory (LSTM) networks](04-05.md)
6. [4.6. Deep learning applications in groundwater-level and recharge prediction](04-06.md)
7. [4.7. Model training, regularization, and hyperparameter optimization](04-07.md)
8. [4.8. Overfitting, underfitting, and model generalization](04-08.md)

## Worked calculation

For a neuron with standardized rainfall 1.2, pumping −0.5, weights 0.6 and −0.4, and bias 0.1, $z=0.6(1.2)-0.4(-0.5)+0.1=1.02$. ReLU gives 1.02. The sign of a single learned weight is not generally interpretable in a multilayer network, especially with correlated inputs and hidden representations.

## Practical session and exercises

[Lab 4: MLP, CNN and LSTM](../labs/04-neural-networks.ipynb). The notebook uses small CPU networks and chronological/spatial splits, with loss curves and baselines.

1. Change sequence length and compare forecast skill on validation data.
2. Explain why overlapping image patches must not be randomly split across train and test regions.
3. Compare a network with and without weight decay. Discuss variation across seeds.
4. Sketch a neural model with a positive recharge output and explain why positivity alone does not guarantee a valid water balance.

## Reading

[Dive into Deep Learning](https://d2l.ai/), neural networks, convolutional networks, recurrent networks and optimization; [ISLP, Chapter 10](https://www.statlearning.com/); [Shen (2018)](https://doi.org/10.1029/2018WR022643); [Zhang et al. (2023)](https://doi.org/10.5194/hess-27-83-2023).
