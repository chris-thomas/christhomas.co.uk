---
title: Tabular data analysis with deep neural nets
date: '2019-09-09'
slug: tabular-data-analysis-with-deep-neural-nets
category: Deep Learning Fundamentals
featured: false
summary: Deep neural networks are an effective technique for tabular data analysis, using categorical embeddings, preprocessing, and regularisation with less feature engineering.
---

Deep neural networks are now an effective technique for tabular data analysis, requiring little feature engineering and less maintenance than other techniques.

Currently in the machine learning area for tabular data regression and classification tasks the best performing techniques are widely regarded as Random Forests, Gradient Boosting machines, and K Nearest Neighbours, with older techniques such as Support Vector Machines, which suffer from the curse of dimensionality, finally starting to be used less.

For most practitioners deep neural networks are viewed as being useful for tasks such as computer vision, image processing, language processing/understanding and signal processing.

Over the last couple of years there has been great success with using Deep Neural Networks for tabular data regression and classification, with notable deep learning practitioners such as Jeremy Howard using deep neural networks 90% of the time and usually Random Forests or other approaches for the remaining 10%.

Deep Neural Networks are both reliable and effective for making predictions on tabular data. Previously some practitioners regarded Random Forests as the best technique for tabular data analysis 99% of the time. For more information see my article on [Random forests - a free lunch that's not cursed](/blog/2019/02/11/random-forests---a-free-lunch-thats-not-cursed/).

### Examples where deep neural networks can be used for tabular data analysis

There are many tabular data analysis tasks that a deep neural network model can be trained to perform:

- Fraud detection
- Sales forecasting
- Product failure prediction
- Pricing
- Credit risk
- Customer retention/churn
- Recommendation systems
- Ad optimisation
- Anti-money laundering
- Resume screening
- Sales prioritisation
- Call center routing
- Store layout
- Store location optimisation
- Staff scheduling

*(Source: fast.ai course v3)*

For some of these above usages there could be ethical concerns; see the notes on ethics further below in this article.

For instance, Pinterest replaced gradient boosting machines with neural nets as they required less feature engineering, were more accurate and required less maintenance.

## Feature engineering

Most current thinking in machine learning is to use feature engineering to preprocess your data to remove features, sometimes to make assumptions about the features the practitioner thinks are in the data. People used to classical statistics are used to removing parameters.

Feature engineering is still needed when using deep neural networks for tabular data, albeit much less. The feature engineering that is required needs much less maintenance. Ideally with tabular data analysis with neural networks features aren't removed: all of the data can be kept and augmented.

Some features may need to be carefully reviewed as to whether they may discriminate; see the ethics section further below in this article.

### Categorical and continuous variables

The data will have categorical and continuous variables. Continuous variables are numbers such as age or weight; they have an infinite number of values between any two values. Categorical variables are those that have a selection from a discrete group, for example marital status or breed of dog.

Continuous data can be fed into the Neural Network as numbers in the same way as you would pixel values into a Deep Neural Network.

### Feature preprocessing

Training a deep neural network will not do all of the required feature engineering on its own; it will find non-linearities and interactions between the features.

Where transforms would be used in image based data, instead preprocessors are used to process the tabular data once, in advance of training.

This preprocessing should include filling missing data. For continuous data the missing values can be replaced with the median for the data set. It is also important for the Neural Network to be aware the feature was missing for that data row. A new feature can be added to indicate there was a missing value for that feature in that row, as in itself this could be valuable information. This prevents the missing feature value from skewing the predictions whilst remaining aware that the row is missing data for a feature.

Continuous variables can be normalised by subtracting the feature's mean and dividing by the feature's standard deviation. This makes it easier for the neural network to train.

The preprocessing that is applied to the training set must be applied to the validation and test sets in the same way.

### Embeddings for categorical variables

For each categorical variable a trainable matrix of weights can be created, with a row for each category/class in the categorical variable. These matrices are known as embeddings. The result of this embedding matrix multiplied by a one hot encoded vector representing the category/class for the data row is then used as an input into the Neural Network. These are trained to become a set of biases for each category/class within each categorical variable.

## Deep neural network architectures for tabular data analysis

A simple fully connected deep neural network is sufficient for almost all tabular data analysis tasks, such as the network outlined below.

![Neural Network architecture for Tabular data analysis](/blog/tabular-data-analysis/tabular-nn-architecture.jpg)

*Neural Network architecture for tabular data analysis. Source: Christopher Thomas.*

### Input layer

For the input layer the inputs are the number of continuous variables in addition to the result from each of the categorical variable embedding matrices. Each embedding matrix is multiplied by a one hot encoded vector for the data row's class in each of the categorical variables to form part of the input.

For a complex tabular data analysis task this layer might have 1,000 output activations.

The matrix multiplication is a linear function.

The non-linearity in most cases should be a rectified linear unit (ReLU) or one of its variants. Batch Normalisation can be applied after the non-linearity to avoid overfitting.

### Intermediate layer

The intermediate layer will have the same number of inputs as the output activations from the last layer, 1,000 inputs in the example for the input layer. For a complex tabular data analysis task this layer might have 500 output activations.

Again the matrix multiplication is a linear function, the non-linearity in most cases should be a ReLU and batch normalisation can be applied.

In this example there would be 500,000 parameters in the weight matrix. To prevent overfitting, the techniques described below can be applied.

### Output layer

The output layer will have the same number of inputs as the output activations from the last layer, 500 inputs in this example. In most cases there would be a linear transformation to one output, the predicted value.

## Overfitting

Overfitting is essentially matching particular rows of data rather than the features of that data. Preventing overfitting is key to successfully using deep neural networks for tabular data analysis. To help prevent overfitting the following techniques can be applied:

- Weight decay
- Dropout
- Batch normalisation

### Weight decay

Weight decay is implemented so that each time the weights are updated, the weights are multiplied by a factor less than 1, usually between 0.01 and 0.1. This prevents the weights growing too large during training.

This technique was discovered in 1992 and is one of the oldest Neural Network generalisation techniques to reduce overfitting, by Anders Krogh and John A. Hertz in their paper [A Simple Weight Decay Can Improve Generalization](https://papers.nips.cc/paper/563-a-simple-weight-decay-can-improve-generalization.pdf){:target="_blank"}.

### Dropout

For each mini-batch in the training, activations can be randomly removed (dropped out). This prevents overfitting to specific items of data. This was discovered in 2014 and is one of the most important techniques to reduce overfitting in Neural Networks.

![Dropout in neural networks](/blog/tabular-data-analysis/dropout-diagram.png)

*Nitish Srivastava, Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever and Ruslan Salakhutdinov. Source: [JMLR (Srivastava et al., 2014)](http://jmlr.org/papers/volume15/srivastava14a.old/srivastava14a.pdf){:target="_blank"}.*

This was apparently Geoffrey Hinton's inspiration for Dropout:

> "I went to my bank. The tellers kept changing and I asked one of them why. He said he didn't know but they got moved around a lot. I figured it must be because it would require cooperation between employees to successfully defraud the bank. This made me realize that randomly removing a different subset of neurons on each example would prevent conspiracies and thus reduce overfitting."

The Dropout technique can also be applied to the inputs from the embedding matrices.

### Batch normalisation

Batch normalization significantly reduces the ability of a small number of outlying inputs to have too much influence on the trained model and hence reduces overfitting. Also batch normalization can speed up training by an order of magnitude.

This was discovered in 2015 by Sergey Ioffe and Christian Szegedy and is one of the most important techniques to reduce overfitting in Neural Networks: [Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift (arXiv:1502.03167)](https://arxiv.org/abs/1502.03167){:target="_blank"}.

## Data augmentation

Other than the missing data feature augmentation described above, other techniques can help find features hidden in the data.

### Time-series data augmentation

The state of the art results on using Neural Networks with time series data surprisingly don't use Recurrent Neural Networks (RNNs); instead they use features generated based on the time element. This then allows most time series tasks to be regarded as regular tabular tasks.

For example, for a given date the following features could be created from a date feature:

- Day of week (e.g. 6)
- Day of month (e.g. 30)
- Day of year (e.g. 361)
- Week (e.g. 51)
- Month (e.g. 10)
- Year (e.g. 2016)
- Is month start (true/false)
- Is month end (true/false)
- Is Bank holiday (true/false)
- Days until next bank holiday (e.g. 2)
- Days since last bank holiday (e.g. 4)
- Is Black Friday (true/false)
- Days until Black Friday (e.g. 2)
- Days since Black Friday (e.g. 4)
- Elapsed since Unix epoch (e.g. 18148)

This allows behaviour based on certain periodic events to be found, such as changes on payday or in the run up to a bank holiday.

Many of these features can be regarded as a categorical variable and replaced by an embedded matrix.

### Other augmentation

As the number of features is not a problem with training deep neural networks, other datasets can be combined to find new insights, such as weather data.

## Ethics

Ethics in deep learning and machine learning is an important and contentious issue with many differing opinions. When using deep neural networks, in my opinion, practitioners need to be very careful to avoid solely using models that aren't interpretable for high cost decisions. There is an added risk that some non-technical consumers of the trained neural network model actually trust it more than methods they understand, as they believe the algorithm has found some hidden complexity in the data.

In high cost decisions if an interpretable model is close or as accurate it would be a better choice. The [criminal recidivism example](https://arxiv.org/pdf/1811.00731.pdf){:target="_blank"} is an important case not to replicate. The practitioner who designed the model almost always isn't the person that suffers from the result of its usage.

Just because a neural network model is explainable, it may not be interpretable.

Although one of the advantages of using deep neural networks for tabular data analysis is that all the features can be kept, care needs to be taken with those that could discriminate such as ethnicity and gender. Income and location could also inadvertently discriminate against groups. Features should be removed that may discriminate or are only statistically relevant (being out of the control of the individual or group they relate to), for example features like an individual's parents being divorced or a relation having previously offended.

## Conclusions

Using these techniques it is possible to quickly and accurately make predictions on tabular data.

For example, this approach was used to get third place in the [Rossmann Store Sales Kaggle competition](https://www.kaggle.com/c/rossmann-store-sales/leaderboard){:target="_blank"}, and there is an [interview with the 3rd-place entrant](http://blog.kaggle.com/2016/01/22/rossmann-store-sales-winners-interview-3rd-place-cheng-gui/){:target="_blank"}.

Training a deep neural network to do this can be done in a few hours on a typical GPU such as an Nvidia K80 GPU, and in my experiments the model I trained would place me in the top 10 in a late submission.

Applying these techniques myself during the PUBG Finish Placement Kaggle data competition earlier in the year meant I reached 6th place during the competition, although I moved down in the rankings later. The accuracy was over three times better than applying Random Forests.

It is best to try both Random Forests and Neural Networks on your data and see which performs best, then look to fine tune your hyper-parameters on both and see which improves and performs better.

### Why hasn't deep neural network tabular data analysis been more popular

The major issue blocking practitioners from using deep neural networks for tabular data has been the lack of an easy to use library.

With the fast.ai API using PyTorch, there's now an easy to use Tabular learner that will create a Tabular neural network model to match your data. Your data needs to be in a Pandas dataframe, which is the standard format for tabular data in Python. Pandas dataframes can read data from many data stores including CSV, relational databases, Spark and Hadoop.

Thanks to Jeremy Howard and the fast.ai course, where these techniques are explained in detail and are a key source for my knowledge and understanding in this article. For anyone wanting to learn more, in the v3 fast.ai course, lessons 4 and 6 should be of interest.

---

*Originally published on [Medium (Towards Data Science)](https://medium.com/towards-data-science/tabular-data-analysis-with-deep-neural-nets-d39e10efb6e0){:target="_blank"} on 9 September 2019; self-hosted here as the canonical version.*
