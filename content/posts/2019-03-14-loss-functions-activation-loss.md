---
title: Loss functions based on feature activation and style loss
date: '2019-03-14'
slug: feature-based-loss-functions
category: Computer Vision
featured: false
summary: Using intermediate VGG-16 feature activations and Gram matrix style loss to train U-Nets and image-generating CNNs for finer perceptual detail.
---

![Feature activations in Convolutional Neural Networks](/blog/loss-functions-activation-loss/feature-activations-hero.png)

*Feature activations in Convolutional Neural Networks. Source: [Zeiler & Fergus (arXiv:1311.2901)](https://arxiv.org/pdf/1311.2901.pdf){:target="_blank"}.*

Loss functions using these techniques can be used during the training of U-Net based model architectures and could be applied to the training of other Convolutional Neural Networks that are generating an image as their prediction/output.

I've separated this out from my article on [Deep learning based super resolution, without using a GAN](/blog/2019/02/24/deep-learning-based-super-resolution-without-using-a-gan/), to be more generic as I am using similar loss functions on other U-Net based models making predictions on image data. Having this separated makes it easier to reference and keeps my other articles easier to understand.

This is based on the techniques demonstrated and taught in the fast.ai deep learning course.

This loss function is partly based upon the research in the paper *Perceptual Losses for Real-Time Style Transfer and Super-Resolution* and the improvements shown in the fast.ai course (v3).

This paper focuses on feature losses (called perceptual loss in the paper). The research did not use a U-Net architecture as the machine learning community were not aware of them at that time.

![Perceptual Losses for Real-Time Style Transfer and Super-Resolution](/blog/loss-functions-activation-loss/perceptual-losses-arch.png)

*Source: Perceptual Losses for Real-Time Style Transfer and Super-Resolution ([arXiv:1603.08155](https://arxiv.org/abs/1603.08155){:target="_blank"}).*

The loss function used is similar to the loss function in the paper, using VGG-16 but also combined with pixel mean squared error loss and Gram matrix style loss. This has been found to be very effective by the fast.ai team.

## VGG-16

VGG is another Convolutional Neural Network (CNN) architecture devised in 2014; the 16 layer version is utilised in the loss function for training this model.

![VGG-16 Network Architecture](/blog/loss-functions-activation-loss/vgg16-architecture.png)

*VGG-16 Network Architecture. Source: [Neurohive](https://neurohive.io/wp-content/uploads/2018/11/vgg16-1-e1542731207177.png){:target="_blank"}.*

The VGG model, a network pretrained on ImageNet, is used to evaluate the generator model's loss. Normally this would be used as a classifier to tell you what the image is, for example is this a person, a dog or a cat.

The head of the VGG model is the final layers shown as fully connected and softmax in the above diagram. This head is ignored and the loss function uses the intermediate activations in the backbone of the network, which represent the feature detections.

![Different layers in VGG-16](/blog/loss-functions-activation-loss/vgg16-layers.png)

*Different layers in VGG-16. Source: [Neurohive](https://neurohive.io/wp-content/uploads/2018/11/vgg16.png){:target="_blank"}.*

Those activations can be found by looking through the VGG model to find all the max pooling layers. These are where the grid size changes and features are detected.

Heatmaps visualising the layer activations for varied images can be seen in the image below. This shows examples of varied features detected in the different layers of the network.

![Visualisation of feature activations in CNNs](/blog/loss-functions-activation-loss/cnn-feature-heatmaps.png)

*Visualisation of feature activations in CNNs. Source: page 4 of [Zeiler & Fergus (arXiv:1311.2901)](https://arxiv.org/pdf/1311.2901.pdf){:target="_blank"}.*

The training of a model can use this loss function based on the VGG model's activations. The loss function remains fixed throughout the training unlike the critic part of a GAN.

## Feature losses

The feature map has 256 channels by 28 by 28 which are used to detect features such as fur, an eyeball, wings and the type of material among many other types of features. The activations at the same layer for the (target) original image and the generated image are compared using mean squared error or the least absolute error (L1) error for the base loss. These are feature losses. This error function uses L1 error.

This allows the loss function to know what features are in the target ground truth image and to evaluate how well the model's prediction's features match these rather than only comparing pixel difference. This allows the model being trained with this loss function to produce much finer detail in the generated/predicted features and output.

## Gram matrix style loss

A Gram matrix defines a style with respect to specific content. By calculating the Gram matrix for each feature activation in the target/ground truth image, it allows the style of that feature to be defined. If the same Gram matrix is calculated from the activations of the predictions, the two can be compared to calculate how close the style of the feature prediction is to the target/ground truth image.

A Gram matrix is the matrix multiplication of each of the activations and the activation matrix's transpose.

This enables the model to learn and generate predictions of images whose features look correct in their style and in context, with the end result looking more convincing and appearing closer or the same as the target/ground truth.

## Predictions from models trained with this loss function

The generated predictions from trained models using loss functions based on these techniques have both convincing fine detail and style. That style and fine detail may be different aspects of image quality, whether predicting fine pixel detail or predicting correct colours.

Two examples from models trained with loss functions based on this technique, showing how effective a model trained with this feature and style loss function can be:

From my [super resolution experiments](/blog/2019/02/24/deep-learning-based-super-resolution-without-using-a-gan/):

![Super resolution on an image from the DIV2K validation dataset](/blog/loss-functions-activation-loss/super-resolution-div2k.png)

*Super resolution on an image from the DIV2K validation dataset.*

From my [colourisation experiments](/blog/2019/03/14/u-net-deep-learning-colourisation-of-greyscale-images/):

![Enhancement of a Greyscale 1 channel image to a 3 channel colour image](/blog/loss-functions-activation-loss/colourisation-example.png)

*Enhancement of a greyscale 1 channel image to a 3 channel colour image.*

## Fastai

Thank you to the fast.ai team whose courses made it possible to learn about these techniques.

---

*Originally published on [Medium (Towards Data Science)](https://medium.com/towards-data-science/loss-functions-based-on-feature-activation-and-style-loss-2f0b72fd32a9){:target="_blank"} on 14 March 2019; self-hosted here as the canonical version.*
