import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('./Medical-Data-Visualizer/medical_examination.csv')

# 2
df['overweight'] = ( (df['weight'] / (df['height'] / 100) ** 2) > 25).astype(int)

# 3
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(
        df, 
        id_vars=['cardio'],
        value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
    )


    # 6
    df_cat['total'] = 1
    df_cat = df_cat.groupby(['cardio', 'variable', 'value'], as_index=False)['total'].sum()


    # 7
    g = sns.catplot(
        data=df_cat,
        x='variable', y='total', hue='value', col='cardio',
        kind='bar'
    )
    g.set_axis_labels('variable', 'total')
    g.set_titles('cardio = {col_name}')
    g.tight_layout()


    # 8
    fig = g.fig
    return fig


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df.copy()
    df_heat = df_heat[(df_heat['ap_lo'] <= df_heat['ap_hi'])]
    df_heat = df_heat[(df_heat['height'] >= df_heat['height'].quantile(0.025))]
    df_heat = df_heat[(df_heat['height'] <= df_heat['height'].quantile(0.975))]
    df_heat = df_heat[(df_heat['weight'] >= df_heat['weight'].quantile(0.025))]
    df_heat = df_heat[(df_heat['weight'] <= df_heat['weight'].quantile(0.975))]

    # 12
    corr = df_heat[['id', 'age', 'sex', 'height', 'weight', 'ap_hi', 'ap_lo', 'cholesterol', 'gluc', 'smoke', 'alco', 'active', 'cardio', 'overweight']].corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14
    fig, ax = plt.subplots(figsize=(12, 8))

    # 15
    sns.heatmap(
        corr, 
        annot=True, 
        mask=mask, 
        fmt='.1f', 
        center=0, 
        square=True, 
        linewidths=0.5, 
        cbar_kws={'shrink': 0.5}, 
        ax=ax
        )

    # 16
    fig.savefig('heatmap.png')
    return fig
