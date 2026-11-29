---
title: Tabular data analysis with deep neural nets.
date: '2019-09-09'
slug: tabular-data-analysis-with-deep-neural-nets
category: Deep Learning Fundamentals
featured: false
summary: Deep neural networks (DNNs) have emerged as a powerful tool for analyzing tabular data, offering advantages over traditional methods like Random Forests and Gradient Boosting Machines. Unlike these conventional...
---

Deep neural networks (DNNs) have emerged as a powerful tool for analyzing tabular data, offering advantages over traditional methods like Random Forests and Gradient Boosting Machines. Unlike these conventional techniques, DNNs require minimal feature engineering and maintenance, making them suitable for various applications, including fraud detection, sales forecasting, and credit risk assessment. Notably, companies like Pinterest have transitioned to neural networks from gradient boosting machines, citing improved accuracy and reduced need for feature engineering.

In tabular data analysis, datasets typically comprise continuous variables (e.g., age, weight) and categorical variables (e.g., marital status, dog breed). While DNNs can process continuous data directly, preprocessing steps are essential to handle missing values and normalize data. For instance, missing continuous values can be replaced with the median, and an additional feature can indicate the absence of data, ensuring the model accounts for missing information without biasing predictions.

Despite the reduced need for extensive feature engineering, careful preprocessing remains crucial when employing DNNs for tabular data. This includes normalizing continuous variables and appropriately encoding categorical variables to ensure the model effectively captures underlying patterns. Additionally, ethical considerations should be addressed, particularly regarding features that may introduce bias or discrimination into the model. By adhering to these practices, DNNs can serve as reliable and efficient tools for a wide range of tabular data analysis tasks.

Read the full article here:

[Tabular data analysis with deep neural nets](https://medium.com/towards-data-science/tabular-data-analysis-with-deep-neural-nets-d39e10efb6e0){:target="_blank"}
