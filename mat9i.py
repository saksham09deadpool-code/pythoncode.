"""import seaborn as sns
import matplotlib.pyplot as plt

sns.set()
tips = sns.load_dataset("tips")

sns.catplot(
    x="day"
    ,y="total_bill" ,
      hue="smoker",
      kind="strip" ,
      data=tips  
)

plt.show()
""" 
import seaborn as sns
import matplotlib.pyplot as plt
sns.set()
current_palette=sns.color_palette()
sns.palplot(current_palette)
plt.show()