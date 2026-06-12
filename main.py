###**Import Libraries**

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


from google.colab import files
uploaded = files.upload()

# Imort dataset
data = pd.raed_csv('Titanic Dataset.csv')

data.head(5)

"""### **Passengers belonging from which gender survived the most**"""

sns.countplot(data['Gender'], hue=data['Survived'])

"""### **Passengers belonging from which PClass survived the most and the least**"""

sns.countplot(data['Pclass'], hue=data['Survived'])

"""#### **Highest number of passengers belong to Wich Age**"""

sns.displot(data['Age'],kde=False,bins=40)

"""#### **Highest number of passengers belong to which Gender**"""

sns.countplot(data['Gender'])


"""#### **Is SibSp correlated/associated eith Survived feature**"""

sns.countplot(x='Survived', hue='SibSP', data=data, palette="mako")

"""#### **Is Parch correlated/associated with Survived feature**"""

sns.countplot(x='Survived', hue='Parch', data=data, palette="mako")