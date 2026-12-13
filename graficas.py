from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
p=Path(__file__).resolve().parent/'resultados'
df=pd.read_csv(p/'asignaciones_10.csv')
plt.rcParams.update({'font.size':12,'text.color':'#122d46','axes.labelcolor':'#122d46','axes.spines.top':False,'axes.spines.right':False})
for i in [1,2]:
    fig,ax=plt.subplots(figsize=(8,4.35),layout='constrained')
    ax.grid(alpha=.21)
    ax.set_axisbelow(True)
    for n,color,txt in [(1,'#007975','Menor carga'),(2,'#bc4a13','Mayor carga')]:
        if i==1:
            a=df[df.grupo==n]
            ax.scatter(a.trafico,a.ocupacion_pct,s=17,alpha=.52,c=color,label=txt)
        else:
            c=pd.read_csv(p/('comparacion_10.csv' if n==1 else 'comparacion_4.csv'))
            ax.plot(c.k,c.silueta,'o-',color=color,label='10 tramos' if n==1 else '4 tramos')
    if i==1:
        ax.annotate('E0535',(1.2,54.18),(1.54,44),arrowprops=dict(arrowstyle='->'))
        ax.set(xlabel='Tráfico medio (escala de 0 a 2)',ylabel='Ocupación media (%)')
    else:
        ax.set(xlabel='Número de grupos',ylabel='Silueta media',xticks=range(2,7),ylim=(.25,.8))
    ax.legend(frameon=False)
    fig.savefig(p/('grupos.png' if i==1 else 'silueta.png'),dpi=180)
    plt.close(fig)
