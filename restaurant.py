import matplotlib.pyplot as plt
import seaborn as sns
df = sns.load_dataset('tips')
df=df.dropna()
print(df.head())
print(df.info())
sns.barplot(data=df,x="day",y="total_bill",hue="sex")
plt.show()
sns.pairplot(df[["total_bill","tip","size"]])
plt.suptitle("BILL, TIP AND PARTY SIZE",y=1.02)
plt.show()