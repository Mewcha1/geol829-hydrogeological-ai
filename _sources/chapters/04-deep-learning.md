# Chapter 4. Artificial Neural Networks and Deep Learning in Groundwater Studies

## Learning objectives

Describe neurons, backpropagation and training; distinguish MLP, CNN and RNN/LSTM representations; build reproducible neural networks for groundwater forecasting and spatial prediction; identify overfitting and appropriate regularization.

## 4.1. Fundamentals and architecture of artificial neural networks

An artificial neuron computes $z=w^Tx+b$, followed by an activation $a=\phi(z)$. A layer applies this operation to many neurons. ReLU is $\max(0,z)$; sigmoid maps to (0,1); tanh maps to (−1,1). A regression output is commonly linear unless physical bounds motivate a suitable positive or bounded transformation. A binary classification output can be a logit; train with a numerically stable binary cross-entropy loss.

An ANN represents a composition of transformations. The number of layers, units, activation functions, output form and connections determine its architecture. The network is not a literal representation of groundwater processes merely because it is trained on hydrological data.

## 4.2. Feedforward neural networks and multilayer perceptrons

A multilayer perceptron (MLP) maps a fixed-length input vector into predictions:

$$a^{(\ell)}=\phi(W^{(\ell)}a^{(\ell-1)}+b^{(\ell)}),\quad a^{(0)}=x.$$

For a head prediction, inputs may include lagged head, rainfall, PET, pumping and seasonal predictors. MLPs can model nonlinear interactions but do not inherently encode spatial locality or memory. Fixed lag features provide limited history. Standardize inputs and, when useful, the regression target, using only training data. Report errors in original units.

## 4.3. Deep neural networks and learning mechanisms

Backpropagation applies the chain rule to evaluate gradients of a scalar loss with respect to weights. Gradient descent updates $\theta_{k+1}=\theta_k-\eta\nabla_\theta L$. Mini-batch stochastic optimization estimates gradients from subsets; Adam uses adaptive moment estimates. An epoch is one pass through training samples. Learning rate controls step size; too large can cause instability, too small can stall learning.

For MSE $L=(y-\hat y)^2$, the output derivative is $2(\hat y-y)$. Backpropagating this derivative through each layer gives parameter gradients. Automatic differentiation handles the computation but does not justify the choice of target, loss or constraints. Deep learning is often data- and compute-intensive, so compare to ridge, forest and persistence.

## 4.4. Convolutional neural networks (CNNs) for spatial data analysis

A convolutional layer applies shared kernels to local neighborhoods. For a single input channel,

$$z_{ij}=b+\sum_{u,v}K_{uv}x_{i+u,j+v}.$$

A stack of raster channels may include DEM, slope, vegetation and rainfall. Local kernels learn neighborhood patterns; multiple layers increase receptive field. Padding affects edge predictions; pooling reduces resolution. For regression from a patch to well yield, use patches centered at wells; for raster-to-raster predictions, preserve output alignment and nodata masks. Split by regions before extracting overlapping patches, since patch overlap can leak information. A CNN does not know geology unless the input or constraints convey it.

## 4.5. Recurrent neural networks (RNNs) and long short-term memory (LSTM) networks

An RNN updates hidden state $s_t=\tanh(W_xx_t+W_ss_{t-1}+b)$ and can encode sequence history. Repeated multiplication may lead to vanishing or exploding gradients. LSTM introduces gates and a cell state:

$$c_t=f_t\odot c_{t-1}+i_t\odot \tilde c_t,\qquad s_t=o_t\odot\tanh(c_t).$$

The forget, input and output gates ($f_t,i_t,o_t$) depend on the current input and previous hidden state through sigmoid transformations. This can preserve longer hydrological memory. For daily head forecasting, a sequence length of 30 days is a starting choice, not a universal optimum. Test longer memory for slow aquifers and compare with shorter sequences. Define whether future forcing is observed, forecast or unknown.

## 4.6. Deep learning applications in groundwater-level and recharge prediction

Groundwater levels depend on antecedent recharge, aquifer storage, abstraction, boundary heads and exchange with streams. A sequence model can learn delayed responses but may fail under new abstraction or extreme rainfall. For recharge, labels often come from an indirect method or process simulation rather than direct measurements. A network trained on simulated recharge learns the simulator's target, not necessarily true recharge. Where possible, test against independent lysimeter, tracer, water-table fluctuation or water-balance estimates at comparable scale. See [Zhang et al. (2023)](https://doi.org/10.5194/hess-27-83-2023) for coastal groundwater time-series learning.

## 4.7. Model training, regularization, and hyperparameter optimization

Split before normalization. Use a validation period to select architecture, learning rate, number of units, sequence length and stopping epoch. Weight decay (L2), dropout and early stopping can reduce overfitting; dropout is normally disabled during inference. Gradient clipping may stabilize recurrent training. Record seeds, optimizer, loss, batch size, versions and compute. A hyperparameter search should use a fixed budget and compare to simple alternatives. Never select the best epoch using the held-out test period.

## 4.8. Overfitting, underfitting, and model generalization

Underfitting appears as poor training and validation skill; overfitting often appears as improving training loss with deteriorating validation loss. A distribution shift can cause poor validation even without classical overfitting. Plot learning curves, compare residuals by season and well, inspect extremes and report extrapolation limits. For a forecast, train chronologically, choose hyperparameters on a following validation period, and evaluate once on the final test period. For unseen wells, hold out whole well histories. Report a persistence baseline and whether using lagged observed head is operationally realistic.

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
