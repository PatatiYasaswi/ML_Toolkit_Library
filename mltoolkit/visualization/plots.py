import matplotlib.pyplot as plt

def histogram(df, column):

    plt.hist(df[column])
    plt.title(column)
    plt.show()

def boxplot(df, column):

    plt.boxplot(df[column])
    plt.title(column)
    plt.show()

def scatter(df, x, y):

    plt.scatter(df[x], df[y])
    plt.xlabel(x)
    plt.ylabel(y)
    plt.show()