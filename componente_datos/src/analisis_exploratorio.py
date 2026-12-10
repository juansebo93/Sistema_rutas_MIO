"""EDA descriptivo; no entrena ni evalúa modelos de ML."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]

def analizar():
    df=pd.read_csv(ROOT/'data/dataset_transporte.csv')
    out=ROOT/'resultados'; out.mkdir(exist_ok=True)
    resumen=df.groupby('tramo').tiempo_recorrido_min.agg(['count','mean','std','min','median','max'])
    resumen.to_csv(out/'resumen_por_tramo.csv',float_format='%.3f')
    df['factor_tiempo']=df.tiempo_recorrido_min/df.tiempo_base_min
    trafico=df.groupby('trafico').factor_tiempo.agg(['count','mean','std'])
    trafico.to_csv(out/'resumen_trafico.csv',float_format='%.3f')
    fig,ax=plt.subplots(figsize=(7,4)); df.tiempo_recorrido_min.hist(ax=ax,bins=30,color='#267a87',edgecolor='white'); ax.set(xlabel='Tiempo simulado (min)',ylabel='Frecuencia',title='Distribución de tiempos simulados'); fig.tight_layout(); fig.savefig(out/'01_distribucion.png',dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4)); df.boxplot(column='tiempo_recorrido_min',by='tramo',ax=ax,grid=False); fig.suptitle(''); ax.set(title='Tiempo simulado por tramo',xlabel='Tramo dirigido',ylabel='Minutos'); fig.tight_layout(); fig.savefig(out/'02_tramos.png',dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4)); ax.bar(['Bajo','Medio','Alto'],trafico['mean'],color='#267a87'); ax.set(title='Tiempo relativo al tiempo base por nivel de tráfico',ylabel='Tiempo / tiempo base'); fig.tight_layout(); fig.savefig(out/'03_trafico.png',dpi=160); plt.close(fig)
    print(resumen.round(3)); print(trafico.round(3)); print(df.tiempo_recorrido_min.describe().round(3))
    return df

if __name__=='__main__': analizar()
