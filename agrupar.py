"""Perfiles de operación en una red didáctica inspirada en el MIO."""
from pathlib import Path
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

BASE = Path(__file__).resolve().parent
ENTRADAS = ['trafico', 'ocupacion_pct']
PESOS = {'A-B':4, 'A-C':2, 'C-B':1, 'B-D':5, 'C-D':10}
PESOS.update({t[::-1]:v for t,v in list(PESOS.items())})


def preparar(df, n=10):
    red = dict(list(PESOS.items())[:n])
    if df.isna().any().any() or df.duplicated(['id_escenario','tramo']).any():
        raise ValueError('Nulos o tramos repetidos')
    grupos = df.groupby('id_escenario')
    if len(grupos)!=1250 or not grupos.size().eq(n).all():
        raise ValueError('Escenarios incompletos')
    if not df.tramo.map(red).eq(df.tiempo_base_min).all() or not (
            df.origen+'-'+df.destino).eq(df.tramo).all():
        raise ValueError('Red inconsistente')
    if not (df.ocupacion_pct.between(0,100).all() and df.trafico.isin([0,1,2]).all()
            and df.tiempo_recorrido_min.ge(.25).all() and df.hora.isin(range(5,23)).all()
            and df.clima.isin(['seco','lluvia']).all()
            and grupos[['dia_semana','hora','clima']].nunique().eq(1).all().all()):
        raise ValueError('Valores fuera del dominio o contexto inconsistente')
    # Cada tramo pesa lo mismo, independientemente de su duración.
    tabla = grupos[ENTRADAS].mean()
    tabla['exceso_pct'] = ((df.tiempo_recorrido_min/df.tiempo_base_min-1)*100
                           ).groupby(df.id_escenario).mean()
    contexto = grupos[['dia_semana','hora','clima']].first()
    tabla = tabla.join(contexto)
    tabla['pico'] = (~tabla.dia_semana.isin(['sabado','domingo']) &
                     (tabla.hora.between(6,8) | tabla.hora.between(16,19)))
    return tabla


def ajustar(x, k, semilla=42):
    return KMeans(n_clusters=k, n_init=20, random_state=semilla).fit(x)


@threadpool_limits.wrap(limits=1)
def analizar(tabla):
    x = StandardScaler().fit_transform(tabla[ENTRADAS])
    modelos = [ajustar(x,k) for k in range(2,7)]
    comparacion = pd.DataFrame([
        dict(k=m.n_clusters, silueta=silhouette_score(x,m.labels_),
             inercia=m.inertia_) for m in modelos])
    mejor = modelos[comparacion.silueta.idxmax()]
    # Ordenar los nombres facilita comparar ejecuciones.
    orden = mejor.cluster_centers_.sum(axis=1).argsort().argsort()+1
    salida = tabla.assign(grupo=orden[mejor.labels_])
    perfiles = salida.groupby('grupo').agg(
        escenarios=('hora','size'), trafico=('trafico','mean'),
        ocupacion_pct=('ocupacion_pct','mean'), exceso_pct=('exceso_pct','mean'),
        fraccion_pico=('pico','mean'))
    estabilidad = pd.DataFrame([
        dict(semilla=s, ari=adjusted_rand_score(mejor.labels_,
             ajustar(x,mejor.n_clusters,s).labels_)) for s in [1,7,21,99,123]])
    return dict(comparacion=comparacion, perfiles=perfiles.reset_index(),
                asignaciones=salida.reset_index(), estabilidad=estabilidad)


def main():
    destino = BASE/'resultados'
    destino.mkdir(exist_ok=True)
    for n, archivo in [(10,'escenarios_10'), (4,'original_4')]:
        tabla = preparar(pd.read_csv(BASE/'datos'/f'{archivo}.csv'), n)
        for nombre, datos in analizar(tabla).items():
            datos.to_csv(destino/f'{nombre}_{n}.csv', index=False)
            if nombre != 'asignaciones':
                print(n, nombre, datos.to_string(index=False), sep='\n')


if __name__ == '__main__':
    main()
